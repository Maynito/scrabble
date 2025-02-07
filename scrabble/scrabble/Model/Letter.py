
class Letter:

    """This class represents a letter in the game. It has a letter and a value.

    :param letter: The letter of the tile
    :type letter: str
    :param value: The value of the tile
    :type value: int
    """

    def __init__(self, letter : str, value : int):
        """Constructor method"""
        assert isinstance(letter, str), "letter must be a str"
        assert isinstance(value, int), "value must be an int"
        self.letter = letter
        self.value = value

    def get_letter(self) -> str:
        """This method returns the letter of the tile.

        :return: The letter of the tile
        :rtype: str
        """
        return self.letter

    def get_value(self) -> int:
        """This method returns the value of the tile.

        :return: The value of the tile
        :rtype: int
        """
        return self.value

    def __str__(self):
        return "Letter(" + str(self.letter) + ", " + str(self.value) + ")"

    def __eq__(self, other):
        if not isinstance(other, Letter):
            return False
        return self.letter == other.letter and self.value == other.value

    def __ne__(self, other):
        return not self.__eq__(other)
