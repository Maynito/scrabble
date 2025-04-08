from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Letter import Letter


class WordPlacement:
    """This class represents a word placement on the board.
    It contains the word, the start position and the direction of the word.

    :param word: The word to place
    :type word: list[Letter]
    :param player_letters_index: The index of the letter the player used in the word
    :type player_letters_index: list[int]
    :param x: The x position of the start of the word
    :type x: int
    :param y: The y position of the start of the word
    :type y: int
    :param direction: The direction of the word
    :type direction: Direction
    """

    def __init__(self, word: list[Letter], player_letters_index: list[int], x: int, y: int, direction: Direction):
        """Constructor method"""

        assert isinstance(word, list) and all(isinstance(x, Letter)
                                              for x in word), "word must be a list of Letter"
        assert isinstance(player_letters_index, list) and all(isinstance(
            x, int) for x in player_letters_index), "letter_index must be a list of int"
        assert isinstance(x, int), "x must be an int"
        assert isinstance(y, int), "y must be an int"
        assert isinstance(
            direction, Direction), "direction must be a Direction"

        self._word = word
        self._player_letters_index = player_letters_index
        self._x = x
        self._y = y
        self._direction = direction

    def get_word(self) -> list[Letter]:
        """This method returns the word to place.

        :return: The word to place
        :rtype: list[Letter]
        """
        return self._word

    def get_word_str(self) -> str:
        """This method returns the word to place in type str.

        :return: The word to place
        :rtype: str
        """
        word = ""

        for letter in self._word:
            word += letter.get_letter()

        return word

    def get_player_letters_index(self) -> list[int]:
        """This method returns the index of the letter the player used in the word.

        :return: The index of the letter the player used in the word
        :rtype: list[int]
        """
        return self._player_letters_index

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

    def __str__(self):
        to_str = "WordPlacement(" + self.get_word_str() + ", "

        to_str += '[' + ", ".join([str(letter) for letter in self._word]) + ']'

        to_str += ", "

        to_str += '[' + ", ".join([str(letter)
                                   for letter in self._player_letters_index]) + ']'

        to_str += ", " + str(self._x) + ", " + str(self._y) + \
                  ", " + str(self._direction) + ")"
        return to_str

    def __eq__(self, value):
        if not isinstance(value, WordPlacement):
            return False
        return self._word == value.get_word() and self._x == value.get_x() and self._y == value.get_y() and self._direction == value.get_direction()

    def __ne__(self, value):
        return not self.__eq__(value)

    def __hash__(self) -> int:
        return hash((tuple(self._word), self._x, self._y, self._direction))
