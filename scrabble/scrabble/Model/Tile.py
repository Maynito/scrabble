from scrabble.Model.Letter import Letter


class Tile:
    """This class represents a Tile in the game. It has a letter and a multiplier for the word score and letter score.

    :param letter: The letter of the tile
    :type letter: Letter
    :param word_multiplier: The word multiplier for the tile (default: 1)
    :type word_multiplier: int
    :param letter_multiplier: The letter multiplier for the tile (default: 1)
    :type letter_multiplier: int
    """

    def __init__(self, letter: Letter = None, word_multiplier: int = 1, letter_multiplier: int = 1):
        """Constructor method"""
        assert letter is None or isinstance(
            letter, Letter), "letter must be a Letter object"
        assert isinstance(
            word_multiplier, int), "word_multiplier must be an int"
        assert isinstance(letter_multiplier,
                          int), "letter_multiplier must be an int"
        self._letter = letter
        self._word_multiplier = word_multiplier
        self._letter_multiplier = letter_multiplier

    def is_empty(self) -> bool:
        """This method checks if the tile is empty.

        :return: True if the tile is empty, False otherwise
        :rtype: bool
        """
        return self._letter is None

    def set_letter(self, letter: Letter) -> None:
        """This method sets the letter of the tile.

        :param letter: The letter to set
        :type letter: Letter
        :return: None
        """
        assert isinstance(letter, Letter) or (
            letter is None), "letter must be a Letter object or None"
        self._letter = letter

    def get_letter(self) -> Letter:
        """This method returns the letter of the tile.

        :return: The letter of the tile
        :rtype: Letter
        """
        return self._letter

    def get_word_multiplier(self) -> int:
        """This method returns the word multiplier for the tile.

        :return: The word multiplier for the tile
        :rtype: int
        """
        return self._word_multiplier

    def get_letter_multiplier(self) -> int:
        """This method returns the letter multiplier for the tile.

        :return: The letter multiplier for the tile
        :rtype: int
        """
        return self._letter_multiplier

    def __str__(self):
        return "Tile(" + str(self._letter) + ", " + str(self._word_multiplier) + ", " + str(
            self._letter_multiplier) + ")"

    def __eq__(self, other):
        if other is None or not isinstance(other, Tile):
            return False
        return self._letter == other.get_letter() and self._word_multiplier == other.get_word_multiplier() and self._letter_multiplier == other.get_letter_multiplier()

    def __ne__(self, other):
        return not self.__eq__(other)
