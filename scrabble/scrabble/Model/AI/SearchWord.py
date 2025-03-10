import itertools

from gaddag import GADDAG
from copy import deepcopy

from scrabble.Model.Rack import Rack
from scrabble.Model.Board import Board
from scrabble.Model.Letter import Letter
from scrabble.Model.Tile import Tile


class SearchWord:
    def __init__(self, words: dict):
        assert isinstance(words, dict), "words must be a dict"
        self.gaddag = GADDAG(words)

    def find_possible_words(self, rack: Rack, board: Board) -> set[tuple[str, str]]:
        """
            This method finds all possible words that can be formed with the letters in the rack and the letters on the board.
            It returns a list of tuples. Each tuple contains a word and a list of coordinates where the word can be placed.

            :param rack: The rack of the player
            :type rack: Rack
            :param board: The game board
            :type board: Board
            :return: A set of tuples. Each tuple contains a word and a list of coordinates where the word can be placed
            :rtype: set[tuple[str, list[tuple[int, int]]]]
        """
        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(board, Board), "board must be a Board object"

        anchor_squares = self._get_anchor_squares(board)
        directions = [(1, 0), (0, 1)]  # Horizontal (dx=1, dy=0) and Vertical (dx=0, dy=1)

        prefix_suffix = ["left", "right"]

        possible_words = set()

        for x, y in anchor_squares:
            if x + 1 < board.get_width() and not board.get_tile(x + 1, y).is_empty():
                dx, dy = directions[0]
                suffix = self._get_suffix(board, x, y, dx, dy)

                for word in self.gaddag.ends_with(suffix):
                    if self._possible_with_rack(word, rack, suffix, prefix_suffix[1]):
                        if self._validate_placement(word, x - len(word), y, dx, dy, board):
                            move = self._get_word_move(word, x - len(word), y, dx, dy, suffix, prefix_suffix[1])
                            possible_words.add((move, str(word).upper()))

            if y + 1 < board.get_height() and not board.get_tile(x, y + 1).is_empty():
                dx, dy = directions[1]
                suffix = self._get_suffix(board, x, y, dx, dy)

                for word in self.gaddag.ends_with(suffix):
                    if self._possible_with_rack(word, rack, suffix, prefix_suffix[1]):
                        if self._validate_placement(word, x, y - len(word), dx, dy, board):
                            move = self._get_word_move(word, x, y, dx, dy, suffix, prefix_suffix[1])
                            possible_words.add((move, str(word).upper()))

            if x - 1 >= 0 and not board.get_tile(x - 1, y).is_empty():
                dx, dy = directions[0]
                prefix = self._get_prefix(board, x, y, dx, dy)

                for word in self.gaddag.starts_with(prefix):
                    if self._possible_with_rack(word, rack, prefix, prefix_suffix[0]):
                        if self._validate_placement(word, x, y, dx, dy, board):
                            move = self._get_word_move(word, x, y, dx, dy, prefix, prefix_suffix[0])
                            possible_words.add((move, str(word).upper()))

            if y - 1 >= 0 and not board.get_tile(x, y - 1).is_empty():
                dx, dy = directions[1]
                prefix = self._get_prefix(board, x, y, dx, dy)

                for word in self.gaddag.starts_with(prefix):
                    if self._possible_with_rack(word, rack, prefix, prefix_suffix[0]):
                        if self._validate_placement(word, x, y, dx, dy, board):
                            move = self._get_word_move(word, x, y, dx, dy, prefix, prefix_suffix[0])
                            possible_words.add((move, str(word).upper()))

        return possible_words

    def _possible_with_rack(self, word, rack, prefix_suffix, part):
        # Remove the prefix from the word

        if part == "left":
            word_part = word[len(prefix_suffix):]
        else:
            word_part = word[:-len(prefix_suffix)]

        # Create a copy of the rack to manipulate
        available_tiles = [letter.get_letter().lower() for letter in rack.get_letters()]

        if len(word_part) > len(available_tiles) or len(word_part) == 0:
            return False

        for letter in word_part:
            if letter in available_tiles:
                available_tiles.remove(letter)
            else:
                return False

        return True

    def _get_anchor_squares(self, board: Board) -> list[tuple[int, int]]:
        """
        This method finds all the anchor squares on the board.

        :param board: The game board
        :type board: Board
        :return: A list of anchor squares
        :rtype: list[tuple[int, int]]
        """

        assert isinstance(board, Board), "board must be a Board object"

        anchor_squares = []
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        for x in range(board.get_width()):
            for y in range(board.get_height()):
                if board.get_tile(x, y).is_empty():
                    for dx, dy in dirs:
                        if 0 <= x + dx < board.get_width() and 0 <= y + dy < board.get_height() and not board.get_tile(x + dx, y + dy).is_empty():
                            anchor_squares.append((x, y))

        return anchor_squares

    def _get_prefix(self, board: Board, x: int, y: int, dx: int, dy: int) -> str:
        """ Get prefix by moving backward from anchor. """
        prefix = ""
        while 0 <= x - dx < board.get_width() and 0 <= y - dy < board.get_height() and not board.get_tile(x - dx,
                                                                                                          y - dy).is_empty():
            x -= dx
            y -= dy
            prefix = board.get_tile(x, y).get_letter().get_letter() + prefix
        return prefix

    def _get_suffix(self, board: Board, x: int, y: int, dx: int, dy: int) -> str:
        """ Get suffix by moving forward from anchor. """
        suffix = ""
        while 0 <= x + dx < board.get_width() and 0 <= y + dy < board.get_height() and not board.get_tile(x + dx,
                                                                                                          y + dy).is_empty():
            x += dx
            y += dy
            suffix += board.get_tile(x, y).get_letter().get_letter()
        return suffix

    def _validate_placement(self, word: str, x: int, y: int, dx: int, dy: int, board: Board) -> bool:
        """ Validate if word can be placed on the board. """
        board_copy = deepcopy(board)
        for letter in word:
            if 0 <= x < board_copy.get_width() and 0 <= y < board_copy.get_height():
                if not board_copy.get_tile(x, y).is_empty() and board_copy.get_tile(x, y).get_letter().get_letter() != letter:
                    return False
                if board_copy.get_tile(x, y).is_empty():
                    board_copy.set_tile(x, y, Tile(Letter(letter)))
            x += dx
            y += dy
        return True

    def _get_word_move(self, word: str, x: int, y: int, dx: int, dy: int, prefix_suffix: str, left_right: str) -> str:
        """ Generate the move where the word will be placed. """

        builder = []

        if dx == 1:
            if left_right == "left":
                builder.append(str(chr(y + 97)))
                builder.append(str(x - len(str(prefix_suffix))))
                builder.append("h")
            elif left_right == "right":
                builder.append(str(chr(y + 97)))
                builder.append(str(x + 2))
                builder.append("h")
        elif dy == 1:
            if left_right == "left":
                builder.append(str(chr(y + 97 - len(str(prefix_suffix)))))
                builder.append(str(x))
                builder.append("v")
            elif left_right == "right":
                builder.append(str(chr(y + 97 - len(str(word)) + len(str(prefix_suffix)) + 1)))
                builder.append(str(x))
                builder.append("v")

        return ''.join(builder)



    def get_all_words_from_rack(self, rack: Rack) -> set[str]:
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
                if word in self.gaddag:
                    possible_words.add(word)

        return possible_words
