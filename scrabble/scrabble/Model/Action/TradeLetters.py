from scrabble.utils import printDebug, printVerbose
from scrabble.Model.Letter import Letter


class TradeLetters:
    """This class represents the trade of a letter in the game.

    :param letter: The letter to trade
    :type letter: Letter
    """

    def __init__(self, letter: Letter):
        """Constructor method"""
        self.letter = letter

        printDebug("TradeLetters created: " + str(self))

    def get_letter(self) -> Letter:
        """This method returns the letter to trade.

        :return: The letter to trade
        :rtype: Letter
        """
        return self.letter

    def __str__(self):
        return "TradeLetters(" + str(self.letter) + ")"

