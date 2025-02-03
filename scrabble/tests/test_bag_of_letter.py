from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Letter import Letter

def test_bag_of_letter():
    """Test the bag of letters class."""
    letter = Letter("A", 1)
    bag = BagOfLetters([letter])
    bag_bis = BagOfLetters([letter])
    assert bag == bag_bis

    letter2 = Letter("B", 2)
    bag2 = BagOfLetters([letter, letter2])
    assert bag != bag2

    #todo all tests