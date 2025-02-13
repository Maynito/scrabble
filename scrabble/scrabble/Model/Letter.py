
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
        self._letter = letter
        self._value = value

    def get_letter(self) -> str:
        """This method returns the letter of the tile.

        :return: The letter of the tile
        :rtype: str
        """
        return self._letter

    def get_value(self) -> int:
        """This method returns the value of the tile.

        :return: The value of the tile
        :rtype: int
        """
        return self._value

    def __str__(self):
        return "Letter(" + str(self._letter) + ", " + str(self._value) + ")"

    def __eq__(self, other):
        if not isinstance(other, Letter):
            return False
        return self._letter == other.get_letter() and self._value == other.get_value()

    def __ne__(self, other):
        return not self.__eq__(other)
