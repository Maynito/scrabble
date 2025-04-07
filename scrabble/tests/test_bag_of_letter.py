from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Letter import Letter


def test_bag_of_letters():
    # Initialize test cases
    letter_a = Letter("A", 1)
    letter_b = Letter("B", 2)
    letter_c = Letter("C", 1)
    bag = BagOfLetters([letter_a, letter_b, letter_c])
    empty_bag = BagOfLetters([])

    # Test str
    assert str(empty_bag) == "BagOfLetters([])"
    assert str(
        bag) == "BagOfLetters([Letter(A, 1, False), Letter(B, 2, False), Letter(C, 1, False)])"

    # Test equality
    bag_bis = BagOfLetters([letter_a])
    assert bag_bis != bag

    bag_different = BagOfLetters([letter_a, letter_b])
    assert bag != bag_different

    bag_duplicate = BagOfLetters([letter_a, letter_a])
    assert bag_different != bag_duplicate

    bag_other_letter = BagOfLetters([letter_a, letter_c])
    assert bag != bag_other_letter
    assert bag_different != bag_other_letter
    assert bag_duplicate != bag_other_letter

    assert bag != "not a bag"

    # Test is_empty method
    assert empty_bag.is_empty() == True
    assert bag.is_empty() == False

    # Test drawing
    drawn_letters = bag.draw(1)
    assert len(drawn_letters) == 1
    assert drawn_letters[0] not in bag.get_letters()

    bag.add(drawn_letters[0])
    assert drawn_letters[0] in bag.get_letters()

    initial_size = len(bag.get_letters())
    drawn_letters = bag.draw(2)
    assert len(drawn_letters) == 2
    for letter in drawn_letters:
        assert letter not in bag.get_letters()
    assert len(bag.get_letters()) == initial_size - 2

    # Test drawing more letters than available
    try:
        bag.draw(10)
        assert False
    except ValueError:
        assert True

    not_a_number = "not a number"
    try:
        bag.draw(not_a_number)
        assert False
    except AssertionError:
        assert True

    negative_number = -1
    try:
        bag.draw(negative_number)
        assert False
    except AssertionError:
        assert True

    # Test adding a letter to the bag
    bag.add(letter_b)
    assert len(bag.get_letters()) == initial_size - 1
    assert letter_b in bag.get_letters()
