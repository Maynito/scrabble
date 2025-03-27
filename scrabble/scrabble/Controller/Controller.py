import os
from scrabble.Communication.Response.ContollerSuccess import ControllerSuccess
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Communication.Response.SuccessCode import SuccessCode
from scrabble.Model.GameMode.EndType import EndType
from scrabble.services.Logger import Logger

from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType

from scrabble.Model.Action.Action import Action
from scrabble.Model.Model import Model
from scrabble.Model.SaveLoadManager import SaveLoadManager

from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode
from scrabble.Model.GameMode.SuperGameMode import SuperGameMode

from scrabble.Communication.Response.ControllerException import ControllerException


class Controller:
    """This class represents the controller of the game.

    :param communication: The communication between the view and the controller
    :type communication: Communication
    """

    def __init__(self, communication: Communication, logger: Logger):
        """Constructor method"""
        assert isinstance(communication, Communication), "communication must be a Communication"
        assert isinstance(logger, Logger), "logger must be a Logger"
        self._communication = communication
        self._model : Model | None = None
        self._logger = logger
        self._save_load_manager = SaveLoadManager()

    def start(self):
        """This method starts the controller."""

        try:
            while True:
                request = self._communication.receive_request()
                if request.get_type() == RequestType.QUIT:
                    self.finish()
                    self._communication.send_response(Response(ResponseType.CONTROLLER_SUCCESS, ControllerSuccess(SuccessCode.QUIT, None)))
                    break

                response = self._handle_request(request)
                self._communication.send_response(response)
        except Exception as e:
            self._logger.debug("Critical error: " + str(e))
            self._communication.send_response(Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.CRITICAL_ERROR, None)))


    def finish(self):
        """This method finishes the controller.
        Save the game if it is not finished."""

        self._logger.debug("Finishing controller")

        if self._model is not None:
            game = self._model.get_game()
            game_mode = self._model.get_game_mode()
            end = game_mode.is_game_over(game)
            if end == EndType.NOT_ENDED:
                path = __file__
                path = os.path.dirname(path)
                path = os.path.dirname(path)
                path = os.path.join(path, "resources", "save", "autosave.txt")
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

        self._logger.debug("Request handled: " + str(request))

        if request.get_type() == RequestType.PING:
            return Response(ResponseType.PING, None)
        elif request.get_type() == RequestType.GAME:
            return Response(ResponseType.GAME, self._model.get_game().get_copy())
        elif request.get_type() == RequestType.START_GAME:
            return self._handle_start_game(request.get_request())
        elif request.get_type() == RequestType.ACTION:
            return self._handle_action(request.get_request())
        elif request.get_type() == RequestType.CHANGE_NAME:
            return self._handle_change_name(request.get_request())
        elif request.get_type() == RequestType.SAVE:
            return self._handle_save(request.get_request())
        elif request.get_type() == RequestType.LOAD:
            return self._handle_load(request.get_request())
        elif request.get_type() == RequestType.UNDO:
            return self._handle_undo(request.get_request())
        elif request.get_type() == RequestType.REDO:
            return self._handle_redo(request.get_request())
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
        assert isinstance(start_game, StartGame), "start_game must be a StartGame"

        self._logger.debug("Start game handled: " + str(start_game))

        if start_game.get_game_mode() == GameModeType.CLASSIC:
            self._model = Model(ClassicGameMode())
        elif start_game.get_game_mode() == GameModeType.SUPER:
            self._model = Model(SuperGameMode())

        self._model.set_game(self._model.get_game_mode().init_game(start_game))

        # Start the timer
        if self._model.get_game().is_blitz():
            current_player = self._model.get_game().get_current_player()
            self._model.get_game().get_clock().start(current_player)


        return Response(ResponseType.GAME, self._model.get_game().get_copy())

    def _handle_action(self, action: Action) -> Response:
        """This method handles an action request.

        :param action: The action request to handle
        :type action: Action
        :return: The response
        :rtype: Response
        """
        assert isinstance(action, Action), "action must be an Action"

        self._logger.debug("Action handled: " + str(action))

        game_mode = self._model.get_game_mode()
        game = self._model.get_game()


        # Check clock of the player
        if game.is_blitz():
            player_timer = game.get_clock().get_timer(game.get_current_player())
            elapsed_time = player_timer.get_elapsed_time()
            if player_timer.is_finished():

                game.get_history().add_timeout(game.get_current_player(), elapsed_time)

                end = game_mode.is_game_over(game)

                if end == EndType.NOT_ENDED:
                    next = game_mode.get_next_player(game)
                    self._logger.debug("Setting the next player " + str(next))
                    game.set_current_player(next, handle_clock=True)

                    return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.TIME_OUT, game.get_copy()))
                else:
                    self._logger.debug("Game is over " + str(end))
                    game_mode.end_game(game, end)
                    return Response(ResponseType.GAME, game.get_copy())


        isValid = game_mode.is_action_valid(action, game)
        if isinstance(isValid, bool) and isValid:
            self._logger.debug("Action is valid")

            elapsed_time = 0
            if game.is_blitz():
                player_timer = game.get_clock().get_timer(game.get_current_player())
                elapsed_time= player_timer.stop()
                self._logger.debug(str(game.get_current_player()) + " played in " + str(elapsed_time) + "ms")
                self._logger.debug("Timer stopped " + str(player_timer))



            game_mode.apply_action(action, game, elapsed_time=elapsed_time)
            end = game_mode.is_game_over(game)

            if end == EndType.NOT_ENDED:
                next = game_mode.get_next_player(game)
                self._logger.debug("Setting the next player " + str(next))
                game.set_current_player(next)
                #start the timer of the next player
                if game.is_blitz():
                    game.get_clock().start(next)

            else:
                self._logger.debug("Game is over " + str(end))
                game_mode.end_game(game, end)

        else:
            if isinstance(isValid, bool):
                return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.INVALID_ACTION, None))
            else:
                return Response(ResponseType.CONTROLLER_EXCEPTION, isValid)

        return Response(ResponseType.GAME, game.get_copy())

    def _handle_change_name(self, change_name: ChangeName) -> Response:
        """This method handles a change name request.
        It checks if the name is already taken and changes the name of the player.

        :param change_name: The change name request to handle
        :type change_name: ChangeName
        :return: The response
        :rtype: Response
        """
        assert isinstance(change_name, ChangeName), "change_name must be a ChangeName"

        self._logger.debug("Change name handled: " + str(change_name))

        is_id_valid = False

        # Check size of the name
        if len(change_name.get_name()) > 32:
            controller_exception = ControllerException(ExceptionCode.NAME_TOO_LONG, None)
            return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)

        # Check if name is already taken
        for player in self._model.get_game().get_players():
            if player.get_name() == change_name.get_name():
                controller_exception = ControllerException(ExceptionCode.NAME_ALREADY_USED, None)
                return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)
            if player.get_id() == change_name.get_player_id():
                is_id_valid = True

        if not is_id_valid:
            controller_exception = ControllerException(ExceptionCode.INVALID_ID, None)
            return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)

        self._model.get_game().get_players()[change_name.get_player_id()].set_name(change_name.get_name())

        return Response(ResponseType.GAME, self._model.get_game())

    def _handle_save(self, save: Save) -> Response:
        """This method handles a save request.

        :param save: The save request to handle
        :type save: Save
        :return: The response
        :rtype: Response
        """
        assert isinstance(save, Save), "save must be a Save"

        if self._save_load_manager.save(self._model, save.get_path()) :
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerSuccess(SuccessCode.SAVE, None))
        else :
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.SAVE_ERROR, None))

    def _handle_load(self, load: Load) -> Response:
        """This method handles a load request.

        :param load: The load request to handle
        :type load: Load
        :return: The response
        :rtype: Response
        """
        assert isinstance(load, Load), "load must be a Load"

        model = self._save_load_manager.load(load.get_path())

        if model is None:
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.LOAD_ERROR, None))

        self._model = model
        return Response(ResponseType.GAME, self._model.get_game().get_copy())

    def _handle_undo(self, undo: Action) -> Response:
        """This method handles an undo request.

        :param undo: The undo request to handle
        :type undo: Action
        :return: The response
        :rtype: Response
        """
        assert isinstance(undo, Action), "undo must be a Action"

        self._logger.debug("Undo handled: " + str(undo))

        game = self._model.get_game()

        if game.undo():

            if game.is_blitz():
                # cancel the elapsed time of the current player
                player_timer = game.get_clock().get_timer(game.get_current_player())
                elapsed_time = player_timer.get_elapsed_time()
                player_timer.add(elapsed_time)

            return Response(ResponseType.GAME, game.get_copy())
        else:
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.UNDO_NOT_POSSIBLE, None))

    def _handle_redo(self, redo: Action) -> Response:
        """This method handles a redo request.

        :param redo: The redo request to handle
        :type redo: Action
        :return: The response
        :rtype: Response
        """
        assert isinstance(redo, Action), "redo must be a Action"

        self._logger.debug("Redo handled: " + str(redo))

        game = self._model.get_game()

        if game.redo():

            if game.is_blitz():
                # cancel the elapsed time of the current player
                player_timer = game.get_clock().get_timer(game.get_current_player())
                elapsed_time = player_timer.get_elapsed_time()
                player_timer.add(elapsed_time)

            return Response(ResponseType.GAME, game.get_copy())
        else:
            return Response(ResponseType.CONTROLLER_EXCEPTION, ControllerException(ExceptionCode.REDO_NOT_POSSIBLE, None))


    def __str__(self):
        return "Controller(" + str(self._communication) + ", " + str(self._model) + ")"
