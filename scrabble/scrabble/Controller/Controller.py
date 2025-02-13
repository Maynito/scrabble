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
        self._model = None
        self._logger = logger

    def start(self):
        """This method starts the controller."""

        while True:
            request = self._communication.receive_request()
            if request.get_type() == RequestType.QUIT:
                break

            response = self.handle_request(request)
            self._communication.send_response(response)



    def handle_request(self, request: Request) -> Response:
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
        elif request.get_type() == RequestType.START_GAME:
            return self.handle_start_game(request.get_request())
        elif request.get_type() == RequestType.GAME:
            return Response(ResponseType.GAME, self._model.get_game())
        elif request.get_type() == RequestType.CHANGE_NAME:
            return self.handle_change_name(request.get_request())
        elif request.get_type() == RequestType.SAVE:
            SaveLoadManager.save(self._model, request.get_request().get_path())
        elif request.get_type() == RequestType.LOAD:
            self._model = SaveLoadManager.load()
            
        return None

    def handle_start_game(self, start_game: StartGame) -> Response:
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

        return Response(ResponseType.GAME, self._model.get_game())

    def handle_change_name(self, change_name: ChangeName) -> Response:
        """This method handles a change name request.
        It checks if the name is already taken and changes the name of the player.

        :param change_name: The change name request to handle
        :type change_name: ChangeName
        :return: The response
        :rtype: Response
        """
        assert isinstance(change_name, ChangeName), "change_name must be a ChangeName"

        self._logger.debug("Change name handled: " + str(change_name))

        controller_exception = ControllerException("Name already taken")

        # Check if name is already taken
        for player in self._model.get_game().get_players():
            if player.get_name() == change_name.get_name():
                return Response(ResponseType.CONTROLLER_EXCEPTION, controller_exception)

        self._model.get_game().get_players()[change_name.get_player_id()].set_name(change_name.get_name())

        return Response(ResponseType.GAME, self._model.get_game())


    def set_model(self, model : Model):
        """This method change the current model of the controller
        """
        self._model = model


    def __str__(self):
        return "Controller(" + str(self._communication) + ", " + str(self._model) + ")"






