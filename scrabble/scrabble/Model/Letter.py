class Letter:
    """This class represents a letter in the game. It has a letter and a value.

    :param letter: The letter (default: "?")
    :type letter: str
    :param value: The value of the letter (default: 0)
    :type value: int
    :param blank: Whether the letter is a blank letter (default: False)
    :type blank: bool
    """

    def __init__(self, letter: str = "?", value: int = 0, blank: bool = False):
        """Constructor method"""
        assert isinstance(letter, str), "letter must be a str"
        assert len(letter) == 1, "letter must be a single character"
        assert isinstance(value, int), "value must be an int"
        assert isinstance(blank, bool), "blank must be a bool"
        assert not (letter == "?") or blank, "'?' reserved for blank letters"

        self._letter = letter.upper()
        self._value = value
        self._blank = blank
        self._blank_setted = self._letter != "?"

    def get_letter(self) -> str:
        """This method returns the letter. (automatically uppercased)

        :return: The letter
        :rtype: str
        """
        return self._letter

    def get_value(self) -> int:
        """This method returns the value of the letter.

        :return: The value of the letter
        :rtype: int
        """
        return self._value

    def is_blank(self) -> bool:
        """This method returns whether the letter is a blank letter.

        :return: True if the letter is a blank letter, False otherwise
        :rtype: bool
        """
        return self._blank

    def set_blank_letter(self, letter: str):
        """This method sets the letter to a blank letter.
        Only if the letter is a blank letter and the letter is not already set.

        :param letter: The letter to set
        :type letter: str
        """
        assert isinstance(letter, str), "letter must be a str"
        assert len(letter) == 1, "letter must be a single character"
        assert self._blank, "Letter must be a blank letter"
        assert self._blank_setted == False, "Letter already setted"

        self._letter = letter
        self._blank_setted = True

    def __str__(self):
        return "Letter(" + str(self._letter) + ", " + str(self._value) + ", " + str(self._blank) + ")"

    def __eq__(self, other):
        if not isinstance(other, Letter):
            return False
        return self._letter == other.get_letter() and self._value == other.get_value() and self._blank == other.is_blank()

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self) -> int:
        return hash((self._letter, self._value, self._blank))
