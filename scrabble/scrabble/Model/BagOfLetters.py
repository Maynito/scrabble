from docutils.utils.math.latex2mathml import letters

from scrabble.utils import printDebug, printVerbose
from scrabble.Model.Letter import Letter

import random

class BagOfLetters:

    """This class represents the bag of letters in the game. It contains all the letters that can be drawn by the players.

    :param letters: A list of Letter objects
    :type letters: list[Letter]
    """

    def __init__(self, letters: list[Letter]):
        """Constructor method"""
        self.letters = letters
        printDebug("BagOfLetters created: " + str(self))

    def is_empty(self) -> bool:
        """This method checks if the bag is empty.

        :return: True if the bag is empty, False otherwise
        :rtype: bool
        """
        return len(self.letters) == 0

    def draw(self, n: int) -> list[Letter]:
        """This method draws n random letters from the bag.

        :param n: The number of letters to draw
        :type n: int
        :return: A list of n random letters from the bag or an empty list if the bag is empty
        :rtype: list[Letter]
        """
        if self.is_empty():
            return []

        if n > len(self.letters):
            n = len(self.letters)

        # self.shuffles()
        drawn_letters = self.letters[:n]
        # self.letters = self.letters[n:]
        return drawn_letters

    def add(self, letter: Letter) -> None:
        """This method adds a letter to the bag.

        :param letter: The letter to add
        :type letter: Letter
        :return: None
        """
        self.letters.append(letter)

    def get_letters(self) -> list[Letter]:
        """This method returns the list of letters in the bag.

        :return: The list of letters in the bag
        :rtype: list[Letter]
        """
        return self.letters

    def shuffles(self) -> bool:
        """This method shuffles the bag of letters.

        :return: True if the bag has been shuffled, False otherwise
        :rtype: bool
        """
        random.shuffle(self.letters)
        return True

    def __str__(self):
        if len(self.letters) == 0:
            return "BagOfLetters([])"
        result = "BagOfLetters(["
        for letter in self.letters:
            result += str(letter) + ", "
        return result[:-2] + "])"

    def __eq__(self, other):
        if isinstance(other, BagOfLetters):
            if len(self.get_letters()) != len(other.get_letters()):
                return False

            for letter in self.get_letters():
                if letter not in other.get_letters():
                    return False

                if self.get_letters().count(letter) != other.get_letters().count(letter):
                    return False

            return True

        return False

    def __ne__(self, other):
        return not self.__eq__(other)



