from scrabble.Model.Rack import Rack
from scrabble.Model.Letter import Letter


def test_rack():
    """Test the Rack class."""

    # Test initialization and equality
    rack = Rack([])
    rack_bis = Rack([])
    assert rack == rack_bis

    letter = Letter("A", 1)
    letter2 = Letter("B", 2)

    rack2 = Rack([letter, letter2])
    assert rack != rack2

    # Test adding letters
    rack.add(letter2)
    assert rack != rack_bis
    assert rack != rack2

    rack.add(letter)
    assert rack != rack_bis
    assert rack == rack2

    # Test equality with duplicate letters
    rack3 = Rack([letter, letter])
    rack3_bis = Rack([letter, letter])
    assert rack != rack3
    assert rack3 == rack3_bis

    # Test removing a letter
    rack3.remove(letter)
    assert rack3 != rack3_bis

    # Test comparison with non-Rack objects
    not_a_rack = "not a rack"
    assert rack != not_a_rack

    # Test is_empty method
    assert rack_bis.is_empty() == True
    assert rack.is_empty() == False

    # Test get_letters method
    assert rack.get_letters() == [letter2, letter]
    assert rack_bis.get_letters() == []

    # Test removing all letters
    rack.remove(letter)
    assert rack.get_letters() == [letter2]
    assert rack.is_empty() == False

    rack.remove(letter2)
    assert rack.get_letters() == []
    assert rack.is_empty() == True
    assert rack == rack_bis

    # Test string representation
    assert str(rack) == "Rack([])"
    assert str(rack2) == "Rack([Letter(A, 1, False), Letter(B, 2, False)])"

    # Test equality method (__eq__)
    rack4 = Rack([letter, letter2])
    rack5 = Rack([letter2, letter])
    assert rack4 == rack5

    rack6 = Rack([letter, letter2, letter])
    assert rack4 != rack6
    rack4.add(letter2)
    assert rack4 != rack6

    rack7 = Rack([Letter("C", 3), letter])
    assert rack4 != rack7

    rack8 = Rack([letter])
    assert rack4 != rack8
