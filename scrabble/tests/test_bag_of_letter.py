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

    bag3 = BagOfLetters([letter, letter])
    assert bag2 != bag3

    letter3 = Letter("C", 1)
    bag4 = BagOfLetters([letter, letter3])
    assert bag != bag4
    assert bag2 != bag4
    assert bag3 != bag4

    not_bag = "not a bag"
    assert bag != not_bag

    #other tests
    empty_bag = BagOfLetters([])
    assert bag != empty_bag
    assert empty_bag.is_empty() == True
    assert bag.is_empty() == False

    assert len(empty_bag.draw(0)) == 0
    assert len(empty_bag.draw(1)) == 0

    assert len(bag.draw(0)) == 0
    assert len(bag.draw(1)) == 1
    assert len(bag.draw(2)) == 1

    test = True
    for l in bag.get_letters():
        if l != letter:
            test = False
    assert test == True

    bag.add(letter2)
    assert len(bag.get_letters()) == 2

    test = True
    for l in bag.get_letters():
        if l not in [letter, letter2]:
            test = False
    assert test == True

    assert str(empty_bag) == "BagOfLetters([])"
    assert str(bag) == "BagOfLetters([Letter(A, 1), Letter(B, 2)])"

    assert bag.shuffles() == True
    assert empty_bag.shuffles() == True
