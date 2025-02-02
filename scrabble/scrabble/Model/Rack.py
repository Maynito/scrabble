from scrabble.utils import printDebug, printVerbose
from scrabble.Model.Letter import Letter


class Rack:

    """This class represents the rack of a player. It contains the letters that the player can use to form words.

    :param letters: A list of Letter objects
    :type letters: list[Letter]
    """

    def __init__(self, letters: list[Letter]):
        """Constructor method"""
        self.letters = letters
        printDebug("Rack created: " + str(self))

    def is_empty(self) -> bool:
        """This method checks if the rack is empty.

        :return: True if the rack is empty, False otherwise
        :rtype: bool
        """
        return len(self.letters) == 0

    def get_letters(self) -> list[Letter]:
        """This method returns the list of letters in the rack.

        :return: The list of letters in the rack
        :rtype: list[Letter]
        """
        return self.letters

    def remove(self, letter: Letter) -> None:
        """This method removes a letter from the rack.

        :param letter: The letter to remove
        :type letter: Letter
        :return: None
        """
        self.letters.remove(letter)

    def add(self, letter: Letter) -> None:
        """This method adds a letter to the rack.

        :param letter: The letter to add
        :type letter: Letter
        :return: None
        """
        self.letters.append(letter)

    def __str__(self):
        return "Rack(" + str(self.letters) + ")"

    def __eq__(self, other):
        for letter in self.letters:
            if letter not in other.letters:
                return False
            # check if the number of each letter is the same
            if self.letters.count(letter) != other.letters.count(letter):
                return False
        return True
