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

    rack3 = Rack([letter, letter])
    rack3_bis = Rack([letter, letter])
    assert rack != rack3
    assert rack3 == rack3_bis

    rack3.remove(letter)
    assert rack3 != rack3_bis

    not_a_rack = "not a rack"
    assert rack != not_a_rack

    #other tests

    assert rack_bis.is_empty() == True
    assert rack.is_empty() == False

    assert rack.get_letters() == [letter2, letter]
    assert rack_bis.get_letters() == []

    rack.remove(letter)
    assert rack.get_letters() == [letter2]
    assert rack.is_empty() == False

    rack.remove(letter2)
    assert rack.get_letters() == []
    assert rack.is_empty() == True
    assert rack == rack_bis

    assert str(rack) == "Rack([])"
    assert str(rack2) == "Rack([Letter(A, 1), Letter(B, 2)])"