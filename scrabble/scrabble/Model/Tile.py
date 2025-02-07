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
        assert letter is None or isinstance(letter, Letter), "letter must be a Letter object"
        assert isinstance(word_multiplier, int), "word_multiplier must be an int"
        assert isinstance(letter_multiplier, int), "letter_multiplier must be an int"
        self.letter = letter
        self.word_multiplier = word_multiplier
        self.letter_multiplier = letter_multiplier


    def is_empty(self) -> bool:
        """This method checks if the tile is empty.

        :return: True if the tile is empty, False otherwise
        :rtype: bool
        """
        return self.letter is None

    def set_letter(self, letter: Letter) -> None:
        """This method sets the letter of the tile.

        :param letter: The letter to set
        :type letter: Letter
        :return: None
        """
        assert isinstance(letter, Letter), "letter must be a Letter object"
        self.letter = letter

    def get_letter(self) -> Letter:
        """This method returns the letter of the tile.

        :return: The letter of the tile
        :rtype: Letter
        """
        return self.letter

    def get_word_multiplier(self) -> int:
        """This method returns the word multiplier for the tile.

        :return: The word multiplier for the tile
        :rtype: int
        """
        return self.word_multiplier

    def get_letter_multiplier(self) -> int:
        """This method returns the letter multiplier for the tile.

        :return: The letter multiplier for the tile
        :rtype: int
        """
        return self.letter_multiplier

    def __str__(self):
        return "Tile(" + str(self.letter) + ", " + str(self.word_multiplier) + ", " + str(self.letter_multiplier) + ")"

    def __eq__(self, other):
        if other is None:
            return False
        return self.letter == other.letter and self.word_multiplier == other.word_multiplier and self.letter_multiplier == other.letter_multiplier

    def __ne__(self, other):
        return not self.__eq__(other)