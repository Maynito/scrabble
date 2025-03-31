import random
import os
import multiprocessing

from gaddag import GADDAG
from copy import deepcopy

from scrabble.Model.Rack import Rack
from scrabble.Model.Board import Board
from scrabble.Model.Letter import Letter
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Direction import Direction

class SearchWord:

    def __init__(self, words: dict):
        """
           Constructor method

           :param words: The dictionary of words
           :type words: dict
        """

        assert isinstance(words, dict), "words must be a dict"

        self.new_dict = words
        #if len(words) > 10000:
            self.new_dict = self.reduce_dict(words, 10000)

        self.gaddag = GADDAG(self.new_dict)

    def reduce_dict(self, words: dict, max_size: int) -> dict:
        """
        Reduces the dictionary to the specified max size by randomly sampling elements.

        :param words: The dictionary to reduce
        :param max_size: The maximum size of the reduced dictionary
        :return: The reduced dictionary
        """
        if len(words) <= max_size:
            return words

        keys = list(words.keys())
        sampled_keys = random.sample(keys, max_size)
        reduced_dict = {key: words[key] for key in sampled_keys}
        return reduced_dict


    def find_possible_words(self, rack: Rack, board: Board) -> set[WordPlacement]:
        """
            This method finds all possible words that can be formed with the letters in the rack and the letters on the board.
            It returns a set of WordPlacement objects that represent the possible words that can be placed on the board.


            :param rack: The rack of the player
            :type rack: Rack
            :param board: The game board
            :type board: Board
            :return: A set of WordPlacement objects
            :rtype: set[WordPlacement]
        """

        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(board, Board), "board must be a Board object"

        anchor_squares = self._get_anchor_squares(board)
        directions = [(1, 0), (0, 1)]  # Horizontal (dx=1, dy=0) and Vertical (dx=0, dy=1)
        prefix_suffix = ["left", "right"]
        joker = 0
        available_letters = []
        for letter in rack.get_letters():
            if letter.is_blank():
                joker += 1
            else:
                available_letters.append(letter.get_letter().upper())


        anchor_squares = self._get_anchor_squares(board)

        multiprocessing.set_start_method("spawn", force=True)

        if len(anchor_squares) == 1:
            return self._find_possible_words_single_anchor(rack, board, anchor_squares[0])
        else:
            return self._find_possible_words_multithreading(rack, board)


            for x, y in anchor_squares:
                    for i, (dx, dy) in enumerate(directions):
                        adj_x, adj_y = x + dx, y + dy
                        rev_x, rev_y = x - dx, y - dy

                        """
                        # Check suffix condition (right or down)
                        if 0 <= adj_x < board.get_width() and 0 <= adj_y < board.get_height() and not board.get_tile(adj_x,
                                                                                                                     adj_y).is_empty():
                            suffix = self._get_suffix(board, x, y, dx, dy)
                            for word in self.gaddag.ends_with(suffix):
                                if len(word) > len(suffix):
                                    delta = len(word) - len(suffix) - 1
                                    start_x, start_y = (x - delta, y) if dx else (
                                    x, y - delta)
                                    if self._validate_placement(word, start_x, start_y, dx, dy, board, available_letters):
                                        move = self._get_word_move(word, start_x, start_y, dx, dy, suffix, prefix_suffix[1])
                                        possible_words.add((move, str(word).upper()))
        
        
                        # Check prefix condition (left or up)
                        if 0 <= rev_x < board.get_width() and 0 <= rev_y < board.get_height() and not board.get_tile(rev_x,
                                                                                                                     rev_y).is_empty():
                            prefix = self._get_prefix(board, x, y, dx, dy)
                            for word in self.gaddag.starts_with(prefix):
                                if len(word) > len(prefix):
                                    delta = len(prefix)
                                    start_x, start_y = (x - delta, y) if dx else (x, y - delta)
                                    if self._validate_placement(word, start_x, start_y, dx, dy, board, available_letters):
                                        move = self._get_word_move(word, x, y, dx, dy, prefix, prefix_suffix[0])
                                        possible_words.add((move, str(word).upper()))
                        """

                        # Check contains condition
                        if not (0 <= adj_x < board.get_width() and 0 <= adj_y < board.get_height()):
                            continue

                        tile = board.get_tile(adj_x, adj_y)
                        if tile.is_empty():
                            continue

                        substring = self._get_suffix(board, x, y, dx, dy)
                        for word in self.gaddag.contains(substring):

                            if len(word) <= len(substring):
                                continue

                            for start_x, start_y in self._get_start_position(x + dx, y + dy, dx, dy, word, substring):
                                indices = []
                                if self._validate_placement(word, start_x, start_y, dx, dy, board, available_letters, joker,
                                                            indices):
                                    # move = self._get_word_move(word, start_x, start_y, dx, dy)
                                    # possible_words.add((move, str(word).upper()))
                                    move = self._get_word_placement(word, start_x, start_y, dx, dy, indices, board, rack)
                                    possible_words.add(move)

            return possible_words

    def _find_possible_words_single_anchor(self, rack: Rack, board: Board, anchor_square: tuple[int, int]) -> set[
        WordPlacement]:
        """
        This method finds possible words when there is only one anchor square, using multithreading per available letter.

        :param rack: The rack of the player
        :type rack: Rack
        :param board: The game board
        :type board: Board
        :param anchor_square: The single anchor square (x, y)
        :type anchor_square: tuple[int, int]
        :return: A set of WordPlacement objects
        :rtype: set[WordPlacement]
        """

        x, y = anchor_square
        directions = [(1, 0), (0, 1)]  # Horizontal and Vertical
        joker = 0
        available_letters = []

        for letter in rack.get_letters():
            if letter.is_blank():
                joker += 1
            else:
                available_letters.append(letter.get_letter().upper())

        num_workers = min(os.cpu_count(), len(available_letters))

        with multiprocessing.Pool(processes=num_workers) as pool:
            results = pool.starmap(
                SearchWord._process_letter_for_anchor,
                [(l, x, y, board, directions, available_letters, joker, rack, self.new_dict) for l in available_letters]
            )

        return set().union(*results)

    @staticmethod
    def _process_letter_for_anchor(letter: str, x: int, y: int, board: Board, directions: list, available_letters: list,
                                   joker: int, rack: Rack, new_dict: dict) -> set[WordPlacement]:
        """
        Processes a single letter from available_letters and finds valid word placements.

        :param letter: The letter being processed
        :param x: The x coordinate of the anchor square
        :param y: The y coordinate of the anchor square
        :param board: The game board
        :param directions: Possible word directions (horizontal, vertical)
        :param available_letters: List of available letters
        :param joker: Number of jokers available
        :param rack: The player's rack
        :param new_dict: The dictionary of words
        :return: A set of valid word placements
        """
        possible_words = set()
        gaddag = GADDAG(new_dict)

        for word in gaddag.ends_with(letter):
            if len(word) <= len(available_letters) + joker:
                for i, word_letter in enumerate(word):
                    if word_letter.upper() in available_letters:
                        for dx, dy in directions:
                            start_x, start_y = x - i * dx, y - i * dy
                            indices = []
                            if SearchWord._validate_placement(word, start_x, start_y, dx, dy, board, available_letters,
                                                              joker, indices):
                                move = SearchWord._get_word_placement(word, start_x, start_y, dx, dy, indices, board,
                                                                      rack)
                                possible_words.add(move)

        return possible_words

    def _find_possible_words_multithreading(self, rack: Rack, board: Board) -> set[WordPlacement]:
        """
            This method finds all possible words that can be formed with the letters in the rack and the letters on the board.
            It returns a set of WordPlacement objects that represent the possible words that can be placed on the board.


            :param rack: The rack of the player
            :type rack: Rack
            :param board: The game board
            :type board: Board
            :return: A set of WordPlacement objects
            :rtype: set[WordPlacement]
        """

        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(board, Board), "board must be a Board object"

        anchor_squares = self._get_anchor_squares(board)
        joker = 0
        available_letters = []
        for letter in rack.get_letters():
            if letter.is_blank():
                joker += 1
            else:
                available_letters.append(letter.get_letter().upper())

        possible_words = set()

        num_workers = min(os.cpu_count(), len(anchor_squares))
        chunk_size = max(1, len(anchor_squares) // num_workers)
        chunks = []
        for i in range(0, num_workers):
            start = i * chunk_size
            end = start + chunk_size
            if i == num_workers - 1:
                end = len(anchor_squares)
            chunks.append(anchor_squares[start:end])

        with multiprocessing.Pool(processes=num_workers) as pool:
            results = pool.starmap(SearchWord._process_anchor_squares,
                                   [(chunk, board, available_letters, joker, rack, self.new_dict) for chunk in chunks])

        possible_words = set().union(*results)
        return possible_words

    @staticmethod
    def _process_anchor_squares(sub_squares: list[tuple[int,int]], board: Board, available_letters: list[str], joker: int, rack: Rack, new_dict: dict) -> set[WordPlacement]:
        """
        This method processes the anchor squares and finds all possible words that can be formed with the letters in the rack and the letters on the board.
        It returns a set of WordPlacement objects that represent the possible words that can be placed on the board.

        :param sub_squares: The anchor squares
        :type sub_squares: list[tuple[int, int]]
        :param board: The game board
        :type board: Board
        :param available_letters: The available letters in the rack
        :type available_letters: list[str]
        :param joker: The number of jokers in the rack
        :type joker: int
        :param rack: The rack of the player
        :type rack: Rack
        :param new_dict: The dictionary of words
        :type new_dict: dict
        :return: A set of WordPlacement objects
        :rtype: set[WordPlacement]

        """

        possible_words = set()

        directions = [(0, 1), (1, 0)]
        gaddag = GADDAG(new_dict)

        for x, y in sub_squares:
            for i, (dx, dy) in enumerate(directions):
                adj_x, adj_y = x + dx, y + dy

                if not (0 <= adj_x < board.get_width() and 0 <= adj_y < board.get_height()):
                    continue

                tile = board.get_tile(adj_x, adj_y)
                if tile.is_empty():
                    continue

                substring = SearchWord._get_suffix(board, x, y, dx, dy)
                for word in gaddag.contains(substring):

                    if len(word) <= len(substring):
                        continue

                    for start_x, start_y in SearchWord._get_start_position(x + dx, y + dy, dx, dy, word, substring):
                        indices = []
                        if SearchWord._validate_placement(word, start_x, start_y, dx, dy, board, available_letters, joker,
                                                    indices):
                            move = SearchWord._get_word_placement(word, start_x, start_y, dx, dy, indices, board, rack)
                            possible_words.add(move)

        return possible_words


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
        dirs = [(0, 1), (1, 0)]
        # (0, -1), (-1, 0)

        for x in range(board.get_width()):
            for y in range(board.get_height()):
                if board.get_tile(x, y).is_empty():
                    for dx, dy in dirs:
                        if 0 <= x + dx < board.get_width() and 0 <= y + dy < board.get_height() and not board.get_tile(
                                x + dx, y + dy).is_empty():
                            anchor_squares.append((x, y))

        if len(anchor_squares) == 0:
            anchor_squares.append((board.get_width() // 2, board.get_height() // 2))

        return anchor_squares

    @staticmethod
    def _get_start_position(x: int, y: int, dx: int, dy: int, word: str, substring: str) -> list[tuple[int, int]]:
        """ Get the start position of the word.

            :param x: The x-coordinate of the anchor square
            :type x: int
            :param y: The y-coordinate of the anchor square
            :type y: int
            :param dx: The x-direction
            :type dx: int
            :param dy: The y-direction
            :type dy: int
            :param word: The word to be placed
            :type word: str
            :param substring: The substring of the word
            :type substring: str
            :return: The start position of the word
            :rtype: list[tuple[int, int]]
        """

        substring_first = substring[0]
        word_len, sub_len = len(word), len(substring)
        starts = []

        for i in range(word_len - sub_len + 1):
            if word[i].upper() == substring_first and all(
                    word[i + j].upper() == substring[j] for j in range(1, sub_len)):
                starts.append(((x - (i * dx)), (y - (i * dy))))

        return starts


    """
    def _get_prefix(self, board: Board, x: int, y: int, dx: int, dy: int) -> str:
        
            Get prefix by moving backward from anchor.


            :param board: The game board
            :type board: Board
            :param x: The x-coordinate of the anchor square
            :type x: int
            :param y: The y-coordinate of the anchor square
            :type y: int
            :param dx: The x-direction
            :type dx: int
            :param dy: The y-direction
            :type dy: int
            :return: The prefix of the word
            :rtype: str
        

        prefix = ""
        while 0 <= x - dx < board.get_width() and 0 <= y - dy < board.get_height() and not board.get_tile(x - dx,
                                                                                                          y - dy).is_empty():
            x -= dx
            y -= dy
            prefix = board.get_tile(x, y).get_letter().get_letter() + prefix
        return prefix
        """


    @staticmethod
    def _get_suffix(board: Board, x: int, y: int, dx: int, dy: int) -> str:
        """ Get suffix by moving forward from anchor.


            :param board: The game board
            :type board: Board
            :param x: The x-coordinate of the anchor square
            :type x: int
            :param y: The y-coordinate of the anchor square
            :type y: int
            :param dx: The x-direction
            :type dx: int
            :param dy: The y-direction
            :type dy: int
            :return: The suffix of the word
            :rtype: str
        """

        suffix = ""
        while x + dx < board.get_width() and y + dy < board.get_height() and not board.get_tile(x + dx,
                                                                                                y + dy).is_empty():
            x += dx
            y += dy
            suffix += board.get_tile(x, y).get_letter().get_letter()
        return suffix

    @staticmethod
    def _validate_placement(word: str, x: int, y: int, dx: int, dy: int, board: Board, available_letters: list[str],
                            jokers: int, indices: list[int]) -> bool:
        """ Validate if word can be placed on the board.


            :param word: The word to be placed
            :type word: str
            :param x: The x-coordinate of the anchor square
            :type x: int
            :param y: The y-coordinate of the anchor square
            :type y: int
            :param dx: The x-direction
            :type dx: int
            :param dy: The y-direction
            :type dy: int
            :param board: The game board
            :type board: Board
            :param available_letters: The available letters in the rack
            :type available_letters: list[str]
            :param jokers: The number of jokers in the rack
            :type jokers: int
            :param indices: The indices of the letters in the word that are in the rack
            :type indices: list[int]
            :return: True if the word can be placed, False otherwise
            :rtype: bool
        """

        new_available_letters = deepcopy(available_letters)

        if x < 0 or y < 0:
            return False
        if x >= board.get_width() or y >= board.get_height():
            return False

        if x + dx * len(word) >= board.get_width():
            return False
        if y + dy * len(word) >= board.get_height():
            return False

        word = str(word).upper()
        for i in range(len(word)):
            if board.get_tile(x, y).is_empty():
                if word[i] not in new_available_letters:
                    if jokers > 0:
                        indices.append(i)
                        jokers -= 1
                    else:
                        return False
                else:
                    indices.append(i)
                    new_available_letters.remove(word[i])
            else:
                if board.get_tile(x, y).get_letter().get_letter() != word[i]:
                    return False

            x += dx
            y += dy

        return True


    """
    def _get_word_move(self, word: str, x: int, y: int, dx: int, dy: int) -> str:
            Generate the move where the word will be placed.


            :param word: The word to be placed
            :type word: str
            :param x: The x-coordinate of the anchor square
            :type x: int
            :param y: The y-coordinate of the anchor square
            :type y: int
            :param dx: The x-direction
            :type dx: int
            :param dy: The y-direction
            :type dy: int
            :param prefix_suffix: The prefix or suffix of the word
            :type prefix_suffix: str
            :param left_right: The part of the word (left or right)
            :type left_right: str
            :return: The move where the word will be placed
            :rtype: str

        builder = []

        if dx == 1:
            builder.append(str(chr(y + 97)))
            builder.append(str(x))
            builder.append("h")
        elif dy == 1:
            builder.append(str(chr(y + 97)))
            builder.append(str(x))
            builder.append("v")

        return ''.join(builder)
        """

    @staticmethod
    def _get_word_placement(word: str, x: int, y: int, dx: int, dy: int, indices: list[int], board: Board,
                            rack: Rack) -> WordPlacement:
        """ Generate the move where the word will be placed.


            :param word: The word to be placed
            :type word: str
            :param x: The x-coordinate of the anchor square
            :type x: int
            :param y: The y-coordinate of the anchor square
            :type y: int
            :param dx: The x-direction
            :type dx: int
            :param dy: The y-direction
            :type dy: int
            :param indices: The indices of the letters in the word that are in the rack
            :type indices: list[int]
            :param board: The game board
            :type board: Board
            :param rack: The rack of the player
            :type rack: Rack
            :return: The move where the word will be placed
            :rtype: WordPlacement
        """

        direction = Direction.HORIZONTAL if dx == 1 else Direction.VERTICAL

        word_letter = []
        for i in range(len(str(word))):
            if board.get_tile(x + i * dx, y + i * dy).is_empty():
                new_rack = deepcopy(rack)
                is_in = False
                for letter in new_rack.get_letters():
                    if letter.get_letter() == word[i].upper():
                        word_letter.append(letter)
                        new_rack.remove(letter)
                        is_in = True
                        break

                if not is_in:
                    word_letter.append(Letter(word[i].upper(), 0, True))
            else:
                word_letter.append(board.get_tile(x + i * dx, y + i * dy).get_letter())

        return WordPlacement(word_letter, indices, x, y, direction)
