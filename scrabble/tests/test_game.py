from scrabble.Model.Board import Board
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.Game import Game

def test_board():
    """Test the board class."""
    board = Board(2, 2)
    letter = Letter("A", 1)
    player = Player(0, "player", Rack([]), 0)
    player2 = Player(1, "player2", Rack([]), 0)
    bag = BagOfLetters([letter])
    dictionary = Dictionary()

    game = Game(board, [player, player2], bag, dictionary)
    game2 = game.get_copy()
    assert game == game2

    game3 = game.get_copy()
    game3.get_board().set_tile(1, 1, Tile(letter, 1, 2))
    assert game != game3
    game.get_board().set_tile(1, 1, Tile(letter, 1, 2))
    assert game == game3

    game3.get_players()[0].get_rack().add(letter)
    assert game != game3
    game.get_players()[0].get_rack().add(letter)
    assert game == game3

    #todo all tests