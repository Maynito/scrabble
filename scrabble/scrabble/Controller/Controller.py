from scrabble.utils import printDebug, printVerbose
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.Load import Load
from scrabble.Model.Action.Action import Action
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Model.Model import Model
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode
from scrabble.Model.GameMode.SuperGameMode import SuperGameMode


class Controller:
    """This class represents the controller of the game.

    :param communication: The communication between the view and the controller
    :type communication: Communication
    """


    def __init__(self, communication: Communication):
        """Constructor method"""
        self.communication = communication
        self.model = None

        printDebug("Controller created: " + str(self))

    def start(self):
        """This method starts the controller."""

        while True:
            request = self.communication.receive_request()
            if request.get_type() == RequestType.QUIT:
                break

            response = self.handle_request(request)
            self.communication.send_response(response)



    def handle_request(self, request: Request) -> Response:
        """This method handles a request.

        :param request: The request to handle
        :type request: Request
        :return: The response
        :rtype: Response
        """
        printDebug("Request handled: " + str(request))

        if request.get_type() == RequestType.PING:
            return Response(ResponseType.PING, None)
        elif request.get_type() == RequestType.START_GAME:
            return self.handle_start_game(request.get_request())
        elif request.get_type() == RequestType.GAME:
            return Response(ResponseType.GAME, self.model.get_game())

        return None

    def handle_start_game(self, start_game: StartGame) -> Response:
        """This method handles a start game request.

        :param start_game: The start game request to handle
        :type start_game: StartGame
        :return: The response
        :rtype: Response
        """
        printDebug("Start game handled: " + str(start_game))

        if start_game.get_game_mode() == GameModeType.CLASSIC:
            self.model = Model(ClassicGameMode())
        elif start_game.get_game_mode() == GameModeType.SUPER:
            self.model = Model(SuperGameMode())

        self.model.set_game(self.model.get_game_mode().init_game(start_game))

        return Response(ResponseType.GAME, self.model.get_game())


    def __str__(self):
        return "Controller(" + str(self.communication) + ", " + str(self.model) + ")"






