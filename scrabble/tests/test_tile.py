from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter


def test_tile():

    # test __eq__ and __ne__
    letter = Letter("A", 1)

    tile = Tile()
    tile_bis = Tile()
    tile2 = Tile(letter, 2, 3)
    tile3 = Tile(letter, 2, 3)
    tile4 = Tile(letter)

    assert tile == tile_bis
    assert tile != tile2
    assert tile != tile4

    assert tile2 == tile3
    assert tile2 != tile4

    # other tests
    assert tile.is_empty() == True
    assert tile2.is_empty() == False

    assert tile.get_letter() is None
    assert tile2.get_letter() == letter

    assert tile.get_letter_multiplier() == 1
    assert tile2.get_letter_multiplier() == 3

    assert tile.get_word_multiplier() == 1
    assert tile2.get_word_multiplier() == 2

    tile.set_letter(letter)
    assert tile.get_letter() == letter
    assert tile.is_empty() == False
    assert tile.get_word_multiplier() == 1
    assert tile.get_letter_multiplier() == 1
