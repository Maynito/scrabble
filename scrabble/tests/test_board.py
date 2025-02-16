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

    assert board.get_width() == 2
    assert board.get_height() == 2

    # Test get_tile
    assert board.get_tile(1, 1) == tile
    assert board.get_tile(0, 0) is None

    # Test fill_tile
    letter_b = Letter("B", 3)
    tile_b = Tile(None, 0, 0)
    board.set_tile(0, 0, tile_b)
    board.fill_tile(0, 0, letter_b)
    assert board.get_tile(0, 0).get_letter() == letter_b

    # Test is_blank
    board3 = Board(2, 2)
    board3.set_tile(0, 0, Tile(None, 0, 0))
    board3.set_tile(1, 0, Tile(None, 1, 0))
    board3.set_tile(0, 1, Tile(None, 0, 1))
    board3.set_tile(1, 1, Tile(None, 1, 1))
    assert board3.is_blank()

    board3.fill_tile(0, 0, Letter("C", 2))
    assert not board3.is_blank()

    '''
        def __str__(self):
        msg = "Board(" + str(self._width) + ", " + str(self._height) + "\n"
        for row in self._tiles:
            for tile in row:
                if tile is None:
                    msg += "  None"
                else:
                    msg += "  " + str(tile)
            msg += "\n"
        return msg + ")"
    '''

    # Test __str__
    assert str(board3) == "Board(2, 2\n" \
                         "  Tile(Letter(C, 2, False), 0, 0)  Tile(None, 1, 0)\n" \
                         "  Tile(None, 0, 1)  Tile(None, 1, 1)\n" \
                         ")"

    # Test is_init
    board4 = Board(2, 2)

    assert str(board4) == "Board(2, 2\n" \
                          "  None  None\n" \
                          "  None  None\n" \
                          ")"

    assert not board4.is_init()
    board4.set_tile(0, 0, Tile(None, 0, 0))
    assert not board4.is_init()
    board4.set_tile(1, 0, Tile(None, 1, 0))
    assert not board4.is_init()
    board4.set_tile(0, 1, Tile(None, 0, 1))
    assert not board4.is_init()
    board4.set_tile(1, 1, Tile(None, 1, 1))
    assert board4.is_init()

    assert board4 != "not a board"
