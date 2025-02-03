from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter

def test_tile():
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

    #todo all tests
