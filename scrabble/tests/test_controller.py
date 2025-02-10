from scrabble.Controller.Controller import Controller
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Response.ControllerException import ControllerException

from scrabble.services.Logger import Logger
from scrabble.services.GlobalSettings import GlobalSettings

from scrabble.Communication.Communication import Communication

from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.Model import Model

from scrabble.Model.Board import Board
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.Game import Game

def test_handle_change_name():
    """Test the handle_change_name."""
    board = Board(2, 2)
    letter = Letter("A", 1)
    player = Player(0, "player", Rack([]), 0)
    player2 = Player(1, "player2", Rack([]), 0)
    bag = BagOfLetters([letter])
    dictionary = Dictionary()

    game = Game(board, [player, player2], bag, dictionary)

    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))

    model = Model(GameMode())
    model.set_game(game)

    controller.model = model

    # Test successful name change
    request = ChangeName(0, "Charlie")
    response = controller.handle_change_name(request)
    assert response.response_type == ResponseType.GAME
    assert game.get_players()[0].get_name() == "Charlie"

    # Test name conflict
    request = ChangeName(1, "Charlie")
    response = controller.handle_change_name(request)

    assert response.response_type == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    assert str(response) == "Response(CONTROLLER_EXCEPTION, ControllerException(Name already taken))"

def test_controller():
    test_handle_change_name()
