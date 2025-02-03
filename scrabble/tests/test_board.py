from scrabble.Model.Board import Board
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter

def test_board():
    """Test the board class."""
    board = Board(2, 2)
    board_bis = Board(2, 2)
    assert board == board_bis

    letter = Letter("A", 1)
    tile = Tile(letter, 1, 1)
    board2 = Board(2, 2)
    board2.set_tile(1, 1, tile)
    assert board != board2

    board.set_tile(1, 1, tile)
    assert board == board2

    #todo all tests


