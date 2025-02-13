from scrabble.Model.Action.Direction import Direction

class WordPlacement:

    """This class represents a word placement on the board.
    It contains the word, the start position and the direction of the word.

    :param word: The word to place
    :type word: str
    :param x: The x position of the start of the word
    :type x: int
    :param y: The y position of the start of the word
    :type y: int
    :param direction: The direction of the word
    :type direction: Direction
    :param blank_positions: The positions of the blank letters in the word (default: None)
    :type blank_positions: list[int]
    """

    def __init__(self, word: str, x: int, y: int, direction: Direction, blank_positions: list[int] = None):
        """Constructor method"""
        blank_positions = blank_positions or []

        assert isinstance(word, str), "word must be a str"
        assert isinstance(x, int), "x must be an int"
        assert isinstance(y, int), "y must be an int"
        assert isinstance(direction, Direction), "direction must be a Direction"
        assert isinstance(blank_positions, list) and all(isinstance(x, int) for x in blank_positions), "blank_positions must be a list of int"

        self._word = word
        self._x = x
        self._y = y
        self._direction = direction
        self._blank_positions = blank_positions


    def get_word(self) -> str:
        """This method returns the word to place.

        :return: The word to place
        :rtype: str
        """
        return self._word

    def get_size(self) -> int:
        """This method returns the size of the word to place.

        :return: The size of the word to place
        :rtype: int
        """
        return len(self._word)


    def get_x(self) -> int:
        """This method returns the x position of the start of the word.

        :return: The x position of the start of the word
        :rtype: int
        """
        return self._x

    def get_y(self) -> int:
        """This method returns the y position of the start of the word.

        :return: The y position of the start of the word
        :rtype: int
        """
        return self._y

    def get_direction(self) -> Direction:
        """This method returns the direction of the word.

        :return: The direction of the word
        :rtype: Direction
        """
        return self._direction

    def get_blank_positions(self) -> list[int]:
        """This method returns the positions of the blank letters in the word.

        :return: The positions of the blank letters in the word
        :rtype: list[int]
        """
        return self._blank_positions

    def __str__(self):
        return "WordPlacement(" + str(self._word) + ", " + str(self._x) + ", " + str(self._y) + ", " + str(self._direction) + ", " + str(self._blank_positions) + ")"



