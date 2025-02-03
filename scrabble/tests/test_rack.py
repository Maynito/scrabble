from scrabble.Model.Rack import Rack
from scrabble.Model.Letter import Letter

def test_rack():
    """Test the rack class."""
    rack = Rack([])
    rack_bis = Rack([])

    assert rack == rack_bis

    letter = Letter("A", 1)
    letter2 = Letter("B", 2)

    rack2 = Rack([letter, letter2])
    assert rack != rack2

    rack.add(letter2)
    assert rack != rack_bis
    assert rack != rack2

    rack.add(letter)
    assert rack != rack_bis
    assert rack == rack2

    #todo all tests
