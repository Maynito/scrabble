from scrabble.View.i18n import _
from scrabble.View.View import View
from scrabble.services.Logger import Logger
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Model.Action.Action import Action
from scrabble.Model.Game import Game


#for test
_("test_en")



class ConsoleView(View):
    """This class represents the console view of the game. It contains the communication.

    :param communication: The communication of the view.
    :type communication: Communication
    :param logger: The logger to use
    :type logger: Logger
    """

    def __init__(self, communication: Communication, logger: Logger):
        """Constructor method"""
        assert isinstance(communication, Communication), "communication must be a Communication object"
        assert isinstance(logger, Logger), "logger must be a Logger object"
        super().__init__(communication, logger)

    def run(self):
        """This method runs the console view."""
        print(_("Welcome to the Scrabble game!"))

        # Wait for main to send game start to controller
        self.wait_for_response()

        while True:
            print(_("Please enter a command:"))
            command = input(">")
            request = self.handle_command(command)
            if request is not None:
                self._communication.send_request(request)
                if request.get_type() == RequestType.QUIT:
                    break
                self.wait_for_response()


    def handle_command(self, command: str) -> Request | None:
        """This method handles a command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        self._logger.debug("Command handling: " + command)

        if command == "quit":
            return Request(RequestType.QUIT, None)
        elif command == "ping":
            return Request(RequestType.PING, None)
        elif command == "help":
            self.print_help()


        return None

    def print_help(self):
        """This method prints the help."""
        print(_("todo help"))



    def wait_for_response(self):
        """This method waits for a response."""
        response = self._communication.receive_response()
        self.handle_response(response)

    def handle_response(self, response: Response):
        """This method handles a response.

        :param response: The response to handle
        :type response: Response
        """
        assert isinstance(response, Response), "response must be a Response object"

        self._logger.debug("Response handling: " + str(response))

        if response.get_type() == ResponseType.GAME:
            self.print_game(response.get_response())

        return None

    def print_game(self, game : Game):
        """This method prints the board.

        :param game: The game to print
        :type game: Game
        """
        assert isinstance(game, Game), "game must be a Game object"

        ## show players

        players = game.get_players()
        print("| ", end="")
        for player in players:
            print(player.get_name(), player.get_score(), end=" | ")

        print("")
        print("")

        ## show board
        board = game.get_board()
        print(" ", end="")
        for i in range(int(board.get_width()/10)):
            print(" "*20 + str((i+1)*10))



        print(" ", end=" ")
        for i in range(board.get_width()):
            print(i%10, end=" ")
        print("")


        for i in range(board.get_height()):
            print(chr(ord('A') + i), end=" ")
            for j in range(board.get_width()):
                letter = board.get_tile(i,j).get_letter()
                if letter:
                    print(letter.get_letter(), end=" ")
                else:
                    if i == int(board.get_height()/2) and j == int(board.get_width()/2):
                        print("#", end=" ")
                    else:
                        print("_", end=" ")
            print("")

        print("")


        ## show current player
        current_player = game.get_current_player()
        print("### turn of", current_player.get_name(), "###")
        print("rack :", end=" ")
        for letter in current_player.get_rack():
            if letter.get_letter() != ' ':
                print(letter.get_letter(), end=" ")
            else:
                print('[]', end=" ")

        print("")
        print("")


