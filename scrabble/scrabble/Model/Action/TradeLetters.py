from scrabble.Model.Letter import Letter


class TradeLetters:
    """This class represents the trade of letters in the game.

    :param letters: The letters to trade
    :type letters: list[Letter]
    """

    def __init__(self, letters: list[Letter]):
        assert len(letters) > 0, "The list of letters to trade must not be empty"
        assert all(isinstance(letter, Letter)
                   for letter in letters), "All elements in the list must be of type Letter"
        self._letters = letters

    def get_letters(self) -> list[Letter]:
        """Returns the letters to trade.

        :return: The letters to trade
        :rtype: list[Letter]
        """
        return self._letters

    def __str__(self):
        return "TradeLetters(" + '[' + ', '.join([str(letter) for letter in self._letters]) + '])'

    def __eq__(self, other) -> bool:
        if not isinstance(other, TradeLetters):
            return False

        for letter in self._letters:
            if letter not in other.get_letters():
                return False

        return True

    def __ne__(self, other) -> bool:
        return not self.__eq__(other)

    def __hash__(self) -> int:
        return hash(tuple(self._letters))
