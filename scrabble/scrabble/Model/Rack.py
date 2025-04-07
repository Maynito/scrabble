from tokenize import String

from scrabble.Model.Letter import Letter


class Rack:

    """This class represents the rack of a player. It contains the letters that the player can use to form words.

    :param letters: A list of Letter objects
    :type letters: list[Letter]
    """

    def __init__(self, letters: list[Letter]):
        """Constructor method"""
        assert isinstance(letters, list) and all(isinstance(letter, Letter)
                                                 for letter in letters), "letters must be a list of Letter objects"
        self._letters = letters

    def is_empty(self) -> bool:
        """This method checks if the rack is empty.

        :return: True if the rack is empty, False otherwise
        :rtype: bool
        """
        return len(self._letters) == 0

    def get_letters(self) -> list[Letter]:
        """This method returns the list of letters in the rack.

        :return: The list of letters in the rack
        :rtype: list[Letter]
        """
        return self._letters

    def remove(self, letter: Letter) -> None:
        """This method removes a letter from the rack.

        :param letter: The letter to remove
        :type letter: Letter
        :return: None
        """
        assert isinstance(letter, Letter), "letter must be a Letter object"
        self._letters.remove(letter)

    def add(self, letter: Letter) -> None:
        """This method adds a letter to the rack.

        :param letter: The letter to add
        :type letter: Letter
        :return: None
        """
        assert isinstance(letter, Letter), "letter must be a Letter object"
        self._letters.append(letter)

    def add_multiple(self, letters: list[Letter]) -> None:
        """This method adds multiple letters to the rack.

        :param letters: The letters to add
        :type letters: list[Letter]
        :return: None
        """
        assert isinstance(letters, list) and all(isinstance(letter, Letter)
                                                 for letter in letters), "letters must be a list of Letter objects"
        self._letters.extend(letters)

    def __str__(self):
        if len(self._letters) == 0:
            return "Rack([])"
        result = "Rack(["
        for letter in self._letters:
            result += str(letter) + ", "
        return result[:-2] + "])"

    def __iter__(self):
        return iter(self._letters)

    def __len__(self):
        return len(self._letters)

    def __eq__(self, other):
        if not isinstance(other, Rack):
            return False

        if len(self.get_letters()) != len(other.get_letters()):
            return False

        for letter in self.get_letters():
            if letter not in other.get_letters():
                return False

            if self.get_letters().count(letter) != other.get_letters().count(letter):
                return False

        return True

    def __ne__(self, other):
        return not self.__eq__(other)
