
from scrabble.Model.Letter import Letter

import random


class BagOfLetters:

    """This class represents the bag of letters in the game. It contains all the letters that can be drawn by the players.

    :param letters: A list of Letter objects
    :type letters: list[Letter]
    """

    def __init__(self, letters: list[Letter]):
        """Constructor method"""
        assert isinstance(letters, list) and all(isinstance(letter, Letter)
                                                 for letter in letters), "letters must be a list of Letter objects"
        self._letters = letters

    def is_empty(self) -> bool:
        """This method checks if the bag is empty.

        :return: True if the bag is empty, False otherwise
        :rtype: bool
        """
        return len(self._letters) == 0

    def draw(self, n: int = 1) -> list[Letter]:
        """This method draws n random letters from the bag.

        :param n: The number of letters to draw
        :type n: int
        :return: A list of n random letters from the bag or an empty list if the bag is empty or raise an error if n is greater than the number of letters in the bag
        :rtype: list[Letter]
        """
        assert isinstance(n, int) and n > 0, "n must be a positive integer"

        if n > len(self._letters):
            raise ValueError(
                "The number of letters to draw is greater than the number of letters in the bag")

        draw_list = random.sample(self._letters, n)
        for letter in draw_list:
            self._letters.remove(letter)

        return draw_list

    def add(self, letter: Letter) -> None:
        """This method adds a letter to the bag.

        :param letter: The letter to add
        :type letter: Letter
        :return: None
        """
        assert isinstance(letter, Letter), "letter must be a Letter object"
        self._letters.append(letter)

    def remove(self, letter: Letter) -> None:
        """This method removes a letter from the bag.

        :param letter: The letter to remove
        :type letter: Letter
        :return: None
        """
        assert isinstance(letter, Letter), "letter must be a Letter object"
        if letter in self._letters:
            self._letters.remove(letter)
        else:
            raise ValueError("The letter is not in the bag " + str(letter))

    def get_letters(self) -> list[Letter]:
        """This method returns the list of letters in the bag.

        :return: The list of letters in the bag
        :rtype: list[Letter]
        """
        return self._letters

    def __str__(self):
        if len(self._letters) == 0:
            return "BagOfLetters([])"
        result = "BagOfLetters(["
        for letter in self._letters:
            result += str(letter) + ", "
        return result[:-2] + "])"

    def __len__(self):
        """This method returns the number of letters in the bag."""
        return len(self._letters)

    def __iter__(self):
        """This method returns an iterator over the letters in the bag."""
        return iter(self._letters)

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
