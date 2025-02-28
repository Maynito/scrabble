import itertools

from collections import Counter
from gaddag import GADDAG

from scrabble.Model.Rack import Rack
from scrabble.Model.Board import Board
from scrabble.Model.Letter import Letter
from scrabble.Model.Tile import Tile

class SearchWord:
    def __init__(self, words: dict):
        assert isinstance(words, dict), "words must be a dict"
        self.gaddag = GADDAG(words)

    def find_possible_words(self, rack: Rack, board: Board) -> set[tuple[str, list[tuple[int, int]]]]:
        """
            This method finds all possible words that can be formed with the letters in the rack and the letters on the board.
            It returns a list of tuples. Each tuple contains a word and a list of coordinates where the word can be placed.

            :param rack: The rack of the player
            :type rack: Rack
            :param board: The game board
            :type board: Board
            :return: A list of tuples. Each tuple contains a word and a list of coordinates where the word can be placed
            :rtype: list[tuple[str, list[tuple[int, int]]]]
        """
        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(board, Board), "board must be a Board object"

        return self._get_all_words(rack)

    def _is_anagram(self, word: str, rack: Rack) -> bool:
        """
        This method checks if the word can be formed with the letters in the rack.

        :param word: The word
        :type word: str
        :param rack: The rack of the player
        :type rack: Rack
        :return: True if the word can be formed with the letters in the rack, False otherwise
        :rtype: bool
        """

        assert isinstance(word, str), "word must be a str"
        assert isinstance(rack, Rack), "rack must be a Rack object"

        rack_letters = Counter(letter.get_letter() for letter in rack.get_letters())
        word_letters = Counter(word)

        return all(rack_letters[letter] >= count for letter, count in word_letters.items())


    def _get_all_words(self, rack: Rack) -> list[str]:
        """
        This method finds all the possible words that can be formed from the letters in the rack.

        :param rack: The player's rack
        :type rack: Rack
        :return: A list of all valid words
        :rtype: list[str]
        """

        assert isinstance(rack, Rack), "rack must be a Rack object"

        rack_letters = ''.join(letter.get_letter() for letter in rack.get_letters())

        possible_words = set()

        for length in range(1, len(rack_letters) + 1):
            for subset in itertools.permutations(rack_letters, length):
                word = ''.join(subset)
                if word in self.gaddag and self._is_anagram(word, rack):
                    possible_words.add(word)

        return possible_words
