import multiprocessing as mp
import os
import traceback
from threading import Thread

from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Request.Contest import Contest
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ContollerSuccess import ControllerSuccess
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Response.SuccessCode import SuccessCode
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.AI.Ai_random import RandomAI
from scrabble.Model.AI.Ai_tactical import TacticalAI
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Game import Game
from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.GameMode.SuperGameMode import SuperGameMode
from scrabble.Model.Model import Model
from scrabble.Model.Player import Player
from scrabble.Model.SaveLoadManager import SaveLoadManager
from scrabble.services.Logger import Logger


class Controller:
    """This class represents the controller of the game.

    :param communication: The communication between the view and the controller
    :type communication: Communication
    """

    def __init__(self, communication: Communication, logger: Logger):
        """Constructor method"""
        assert isinstance(
            communication, Communication), "communication must be a Communication"
        assert isinstance(logger, Logger), "logger must be a Logger"
        self._communication = communication
        self._model: Model | None = None
        self._logger = logger
        self._save_load_manager = SaveLoadManager()
        self._ai_process: mp.Process | None = None

    def start(self):
        """This method starts the controller."""
        self._logger.debug("Starting controller")
        try:
            while True:
                request = self._communication.receive_request()
                if request.get_type() == RequestType.QUIT:
                    self._logger.debug("Controller quit")
                    self.finish()
                    self._communication.send_response(Response(
                        ResponseType.CONTROLLER_SUCCESS, ControllerSuccess(SuccessCode.QUIT, None)))
                    break

                response = self._handle_request(request)
                self._communication.send_response(response)
        except Exception as e:
            self._logger.debug("Critical error: " + str(e))
            self._logger.debug(traceback.format_exc())
            self._communication.send_response(Response(
                ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.CRITICAL_ERROR, None)))

    def finish(self):
        """This method finishes the controller.
        Save the game if it is not finished."""

        self._logger.debug("Finishing controller")

        if self._model is not None:
            self._cancel_ai()
            game = self._model.get_game()
            game_mode = self._model.get_game_mode()
            end = game_mode.is_game_over(game)
            if end == EndType.NOT_ENDED:
                path = __file__
                path = os.path.dirname(path)
                path = os.path.dirname(path)
                path = os.path.join(path, "resources", "saves")
                self._logger.debug("Autosaving game to " + path)
                ret = self._save_load_manager.save(self._model, path)
                assert ret, "Autosave failed"

    def _handle_request(self, request: Request) -> Response:
        """This method handles a request.

        :param request: The request to handle
        :type request: Request
        :return: The response
        :rtype: Response
        """
        assert isinstance(request, Request), "request must be a Request"

        self._logger.debug("Handling request : " + str(request))

        if request.get_type() == RequestType.PING:
            return Response(ResponseType.PING, None)
        elif request.get_type() == RequestType.GAME:
            return Response(ResponseType.GAME, self._model.get_game().get_copy())
        elif request.get_type() == RequestType.FINISH:
            self.finish()
            return Response(ResponseType.CONTROLLER_SUCCESS, ControllerSuccess(SuccessCode.FINISH, None))
        elif request.get_type() == RequestType.START_GAME:
            self._cancel_ai()
            return self._handle_start_game(request.get_request())
        elif request.get_type() == RequestType.ACTION:
            return self._handle_action(request.get_request())
        elif request.get_type() == RequestType.CHANGE_NAME:
            return self._handle_change_name(request.get_request())
        elif request.get_type() == RequestType.SAVE:
            return self._handle_save(request.get_request())
        elif request.get_type() == RequestType.LOAD:
            self._cancel_ai()
            return self._handle_load(request.get_request())
        elif request.get_type() == RequestType.UNDO:
            self._cancel_ai()
            return self._handle_undo()
        elif request.get_type() == RequestType.REDO:
            self._cancel_ai()
            return self._handle_redo()
        elif request.get_type() == RequestType.CONTEST:
            return self._handle_contest(request.get_request())
        else:
            assert False, "Other request types ???"

        return None

    def _handle_start_game(self, start_game: StartGame) -> Response:
        """This method handles a start game request.

        :param start_game: The start game request to handle
        :type start_game: StartGame
        :return: The response
        :rtype: Response
        """
        assert isinstance(
            start_game, StartGame), "start_game must be a StartGame"

        self._logger.debug("Handling Start game : " + str(start_game))

        # Load game
        if start_game.get_game_path() is not None:
            return self._handle_load(Load(start_game.get_game_path()))

        # Init game

        if start_game.get_game_mode() == GameModeType.CLASSIC:
            self._model = Model(ClassicGameMode())
        elif start_game.get_game_mode() == GameModeType.SUPER:
            self._model = Model(SuperGameMode())
        else:
            assert False, "Other game modes ???"

        response = self._model.get_game_mode().init_game(start_game)
        if isinstance(response, ControllerException):
            self._logger.verbose("Start game failed")
            return Response(ResponseType.CONTROLLER_EXCEPTION, response)
        elif not isinstance(response, Game):
            self._logger.verbose("Start game failed")
            assert False, "init_game must return a Game or a ControllerException"

        self._logger.verbose("Start game success")

        game = response
        self._model.set_game(game)

        current_player = self._model.get_game().get_current_player()

        # Play the first player
        self._play(current_player)

        return Response(ResponseType.GAME, self._model.get_game().get_copy())

    def _handle_action(self, action: Action) -> Response:
        """This method handles an action request.

        :param action: The action request to handle
        :type action: Action
        :return: The response
        :rtype: Response
        """
        assert isinstance(action, Action), "action must be an Action"

        self._logger.debug("handling action : " + str(action))

        return self._apply_action(action)

    def _apply_action(self, action: Action, i_am_ai: bool = False) -> Response:
        """This method applies the action and change to the next player.

        :param action: The action request to handle
        :type action: Action
        :return: The response
        :rtype: Response
        """
        assert isinstance(action, Action), "action must be an Action"

        self._logger.debug("Apply Action: " + str(action))

        game_mode = self._model.get_game_mode()
        game = self._model.get_game()

        # Check if the game is already finished
        if game.get_end() != EndType.NOT_ENDED:
            self._logger.verbose("Game already finished")
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.GAME_ALREADY_FINISHED, None))

        # Check if the current player is time out
        if game.is_blitz():
            player_timer = game.get_clock().get_timer(game.get_current_player())
            elapsed_time = player_timer.get_elapsed_time()
            if player_timer.is_finished():
                self._logger.verbose("Player Timeout")

                self._cancel_ai()

                game.get_history().add_timeout(game.get_current_player(), elapsed_time)

                end = game_mode.is_game_over(game)

                if end == EndType.NOT_ENDED:
                    self._next_player()
                    return Response(ResponseType.CONTROLLER_EXCEPTION,
                                    ControllerException(ExceptionCode.TIME_OUT, game.get_copy()))
                else:
                    self._logger.verbose("Game Over")
                    self._logger.debug("by " + str(end))
                    game_mode.end_game(game, end)
                    return Response(ResponseType.GAME, game.get_copy())

        # Check if the turn of a AI
        if not i_am_ai and self._model.get_game().get_current_player().is_ai():
            self._logger.verbose("It's the turn of an AI")
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.AI_TURN, None))

        isValid = game_mode.is_action_valid(action, game)
        if isinstance(isValid, bool) and isValid:
            self._logger.debug("Action is valid")

            elapsed_time = 0
            if game.is_blitz():
                player_timer = game.get_clock().get_timer(game.get_current_player())
                elapsed_time = player_timer.stop()
                self._logger.debug( str(game.get_current_player()) + " played in " + str(elapsed_time) + "ms")
                self._logger.debug("Timer stopped " + str(player_timer))

            game_mode.apply_action(action, game, elapsed_time=elapsed_time)

            self._logger.verbose("Action " + str(action.get_action_type()) + " applied")

            end = game_mode.is_game_over(game)

            if end == EndType.NOT_ENDED:
                self._next_player()
            else:
                self._logger.verbose("Game Over")
                self._logger.debug("by " + str(end))
                game_mode.end_game(game, end)

        else:
            if isinstance(isValid, bool):
                self._logger.verbose("Action is not valid")
                return Response(ResponseType.CONTROLLER_EXCEPTION,
                                ControllerException(ExceptionCode.INVALID_ACTION, None))
            else:
                self._logger.verbose("Action is not valid")
                return Response(ResponseType.CONTROLLER_EXCEPTION, isValid)

        return Response(ResponseType.GAME, game.get_copy())

    def _next_player(self) -> None:
        """This method sets the next player of the game.
        change current player to next player
        start the timer of the next player
        and play the next player
        """

        game_mode = self._model.get_game_mode()
        game = self._model.get_game()

        next = game_mode.get_next_player(game)
        self._logger.debug("Setting the next player " + str(next))
        game.set_current_player(next)
        self._play(next)

    def _play(self, player: Player) -> None:
        """
        This method plays the player.
        start the timer of the player
        """

        assert isinstance(player, Player), "player must be a Player"

        self._logger.debug("Play player: " + str(player))

        if self._model.get_game().is_blitz():
            # start the timer of the player
            self._model.get_game().get_clock().start(player)

        if player.is_ai():
            self._play_ai(player)

        # else: human, so nothing to do, wait request

    def _handle_change_name(self, change_name: ChangeName) -> Response:
        """This method handles a change name request.
        It checks if the name is already taken and changes the name of the player.

        :param change_name: The change name request to handle
        :type change_name: ChangeName
        :return: The response
        :rtype: Response
        """
        assert isinstance(
            change_name, ChangeName), "change_name must be a ChangeName"

        self._logger.debug("Handling change name : " + str(change_name))

        is_id_valid = False

        # Check size of the name
        if len(change_name.get_name()) > 32:
            controller_exception = ControllerException(
                ExceptionCode.NAME_TOO_LONG, None)
            self._logger.verbose("Name too long")
            return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)

        # Check if name is already taken
        for player in self._model.get_game().get_players():
            if player.get_name() == change_name.get_name():
                controller_exception = ControllerException(
                    ExceptionCode.NAME_ALREADY_USED, None)
                self._logger.verbose("Name already used")
                return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)
            if player.get_id() == change_name.get_player_id():
                is_id_valid = True

        if not is_id_valid:
            controller_exception = ControllerException(
                ExceptionCode.INVALID_ID, None)
            self._logger.verbose("Invalid player id")
            return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)

        player = self._model.get_game().get_player_by_id(change_name.get_player_id())

        if player.is_ai():
            controller_exception = ControllerException(
                ExceptionCode.AI_CHANGE_NAME_NOT_POSSIBLE, None)
            self._logger.verbose("AI can't change name")
            return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)

        player.set_name(change_name.get_name())

        self._logger.verbose("Name changed successfully")

        return Response(ResponseType.GAME, self._model.get_game().get_copy())

    def _handle_save(self, save: Save) -> Response:
        """This method handles a save request.

        :param save: The save request to handle
        :type save: Save
        :return: The response
        :rtype: Response
        """
        assert isinstance(save, Save), "save must be a Save"

        self._logger.debug("Handling save: " + str(save))

        if self._save_load_manager.save(self._model, save.get_path()):
            self._logger.verbose(str(save.get_path()) + " saved successfully")
            return Response(ResponseType.CONTROLLER_SUCCESS, ControllerSuccess(SuccessCode.SAVE, None))
        else:
            self._logger.verbose(str(save.get_path()) + " saved failed")
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.SAVE_ERROR, None))

    def _handle_load(self, load: Load) -> Response:
        """This method handles a load request.

        :param load: The load request to handle
        :type load: Load
        :return: The response
        :rtype: Response
        """
        assert isinstance(load, Load), "load must be a Load"

        self._logger.debug("Handling load: " + str(load))

        model = self._save_load_manager.load(load.get_path())

        if model is None:
            self._logger.verbose(str(load.get_path()) + " load failed")
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.LOAD_ERROR, None))

        self._logger.verbose(str(load.get_path()) + " loaded successfully")


        self._model = model

        game = self._model.get_game()

        # Play the current player
        current_player = game.get_current_player()
        self._play(current_player)

        return Response(ResponseType.GAME, self._model.get_game().get_copy())

    def _handle_undo(self) -> Response:
        """This method handles an undo request."""

        self._logger.debug("Handling Undo")

        game = self._model.get_game()

        if not game.get_history().isEmptyUndo():

            if game.is_blitz():
                # cancel the elapsed time of the current player
                player_timer = game.get_clock().get_timer(game.get_current_player())
                elapsed_time = player_timer.stop()
                player_timer.add(elapsed_time)

            game.undo()

            # Play the current player
            current_player = game.get_current_player()
            self._play(current_player)

            self._logger.verbose("undo successful")
            return Response(ResponseType.GAME, game.get_copy())
        else:
            self._logger.verbose("undo not possible")
            return Response(ResponseType.CONTROLLER_EXCEPTION,
                            ControllerException(ExceptionCode.UNDO_NOT_POSSIBLE, None))

    def _handle_redo(self) -> Response:
        """This method handles a redo request."""

        self._logger.debug("Handling redo")

        game = self._model.get_game()

        if not game.get_history().isEmptyRedo():
            if game.is_blitz():
                # cancel the elapsed time of the current player
                player_timer = game.get_clock().get_timer(game.get_current_player())
                elapsed_time = player_timer.stop()
                player_timer.add(elapsed_time)

            game.redo()

            # Play the current player
            current_player = game.get_current_player()
            self._play(current_player)

            self._logger.verbose("redo successful")
            return Response(ResponseType.GAME, game.get_copy())

        else:
            self._logger.verbose("redo not possible")
            return Response(ResponseType.CONTROLLER_EXCEPTION,
                            ControllerException(ExceptionCode.REDO_NOT_POSSIBLE, None))


    def _handle_contest(self, contest: Contest) -> Response:
        """
        This method handles a contest request.
        It asks the AI given, the best move to play on the game given (by game path).

        :param contest: The contest request to handle
        :type contest: Contest

        :return: The response
        :rtype: Response
        """

        assert isinstance(contest, Contest), "contest must be a Contest"

        self._logger.debug("Handling contest: " + str(contest))

        # Load game
        model = self._save_load_manager.load(contest.get_game_path())
        if model is None:
            self._logger.verbose(str(contest.get_game_path()) + " contest load failed")
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.CONTEST_GAME_INVALID, None))

        # Create the AI
        ai_type = contest.get_ai_mode()[0]
        ai_options = contest.get_ai_mode()[1]
        ai_thinking_time = contest.get_ai_mode()[2]
        ai = None
        try:
            if ai_type == AiType.RANDOM:
                ai = RandomAI(ai_options, model.get_game_mode(), ai_thinking_time)
            elif ai_type == AiType.TACTICAL:
                ai = TacticalAI(ai_options, model.get_game_mode(), ai_thinking_time)
        except:
            self._logger.verbose("AI creation failed")
            self._logger.debug(traceback.format_exc())
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.CONTEST_AI_INVALID, None))

        if ai is None:
            self._logger.verbose("AI type not valid")
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.CONTEST_AI_INVALID, None))

        action = ai.get_action(model.get_game())

        return Response(ResponseType.CONTROLLER_SUCCESS, ControllerSuccess(SuccessCode.CONTEST, action))




    def _play_ai(self, playerAI: Player) -> None:
        """
        This method plays the AI. Asynchronously.
        Will send the game after apply the AI action.

        :param playerAI: The AI player
        :type playerAI: Player
        """

        assert isinstance(playerAI, Player), "playerAI must be a Player"
        assert playerAI.is_ai(), "playerAI must be an AI"

        self._logger.debug("Play AI playing...")

        result_queue = mp.Manager().Queue()
        self._ai_process = mp.Process(target=_play_ai_process_func, args=(
            self._model.get_game().get_copy(), playerAI, result_queue, self._logger))

        max_reflexion_time = playerAI.get_ai().get_max_reflexion_time() / 1000.0
        thread = Thread(target=self._play_ai_thread_func, args=(
            self._ai_process, result_queue, max_reflexion_time), daemon=True)
        thread.start()

    def _play_ai_thread_func(self, process: mp.Process, result_queue: 'mp.Queue', max_reflexion_time : float) -> None:
        """
        This method wait the result of the Process.

        :param process: The Process to play the AI
        :type process: Process
        :param result_queue: The result_queue to get the Action
        :type result_queue: Queue
        :param max_reflexion_time: The maximum reflexion time of the AI (in seconds)
        :type max_reflexion_time: float
        """

        assert isinstance(process, mp.Process), "process must be a Process"

        process.start()
        self._logger.debug("AI process waiting...")
        process.join(timeout=max_reflexion_time)
        self._logger.debug("AI process finished")

        # check if timeout :
        if process.is_alive():
            self._logger.debug("AI process timeout")
            self._cancel_ai()
            action = Action(ActionType.PASS)
            response = self._apply_action(action, i_am_ai=True)
            if response.get_type() == ResponseType.GAME:
                self._communication.send_response(response)
            elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:
                 # don't care, send game
                res = Response(ResponseType.GAME, self._model.get_game().get_copy())
                self._communication.send_response(res)
            return


        # check canceled :
        if self._ai_process is None:
            self._logger.debug("AI process canceled")
            return

        # check AI process failed
        if process.exitcode != 0:
            assert False, "AI process failed"

        # check if the AI process has a result
        if result_queue.empty():
            self._logger.debug("AI process has no result, probably canceled")

        action = result_queue.get()
        assert isinstance(action, Action), "Ai don't return an Action"

        self._logger.debug("AI process result: " + str(action))

        response = self._apply_action(action, i_am_ai=True)

        if response.get_type() == ResponseType.GAME:
            self._communication.send_response(response)
        elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:
            if response.get_response().get_exception_code() == ExceptionCode.TIME_OUT:  # don't care, send game
                res = Response(ResponseType.GAME,
                               self._model.get_game().get_copy())
                self._communication.send_response(res)
            else:
                assert False, "AI return invalid action ???" + str(response)

        else:
            assert False, "other response from _apply_action ???"

    def _cancel_ai(self):
        """This method cancels the AI thread."""

        if self._ai_process is not None:
            self._ai_process.terminate()
            self._ai_process = None

    def __str__(self):
        return "Controller(" + str(self._communication) + ", " + str(self._model) + ")"


def _play_ai_process_func(game: Game, playerAI: Player, result_queue: 'mp.Queue', logger: Logger) -> None:
    """
    This function is the function to run in the Process.
    It wait the Action from the AI, and put it in the result_queue.

    :param playerAI: The AI player
    :type playerAI: Player
    :param result_queue: The result_queue to put the Action
    :type result_queue: Queue
    """
    assert isinstance(playerAI, Player), "playerAI must be a Player"
    assert playerAI.is_ai(), "playerAI must be an AI"
    logger.debug("AI getting action")
    ai = playerAI.get_ai()
    action = ai.get_action(game)
    assert isinstance(action, Action), "AI don't return an Action"
    result_queue.put(action)
    logger.debug("AI process finished, action: " + str(action))
