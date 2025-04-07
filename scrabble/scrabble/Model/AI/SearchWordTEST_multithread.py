import os
import multiprocessing
import signal

from gaddag import GADDAG

from scrabble.Model.Rack import Rack
from scrabble.Model.Board import Board
from scrabble.Model.Letter import Letter
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Direction import Direction


class Coordinate(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class GlobalInformation:
    def __init__(self, result: set[WordPlacement], gaddag : GADDAG, words: dict, alphabet: list[str], board: Board):
        self.result = result
        self.gaddag = gaddag
        self.words = words
        self.alphabet = alphabet
        self.board = board


def _get_str_letters(letters: list[Letter]) -> str:
    """
        This method returns a string representation of the letters in the list.

        :param letters: The list of letters
        :type letters: list[Letter]
        :return: A string representation of the letters
        :rtype: str
    """

    return "".join([letter.get_letter() for letter in letters])


class SearchWord:

    def __init__(self, words: dict):
        """
           Constructor method

           :param words: The dictionary of words
           :type words: dict
        """

        assert isinstance(words, dict), "dictionary must be a Dictionary"

        # self._gaddag = GADDAG(dictionary.get_dict())
        self._words = words
        #self._alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

        self._alphabet = ['E', 'A', 'I', 'N', 'O', 'R', 'T', 'L', 'S', 'U' ] # only letter value 1


    def find_possible_words(self, rack: Rack, board: Board) -> set[WordPlacement]:
        """
            This method finds all potentially words that can be formed with the letters in the rack and the letters on the board.
            It returns a set of WordPlacement objects that represent the potentially words that can be placed on the board.


            :param rack: The rack of the player
            :type rack: Rack
            :param board: The game board
            :type board: Board
            :return: A set of WordPlacement objects
            :rtype: set[WordPlacement]
        """

        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(board, Board), "board must be a Board object"

        word_placements_found = set()

        top_anchors, left_anchors = self._get_anchors(board)

        # if first turn, board is blank
        if board.is_blank():

            #only search word we can place in the center of the board, with rack

            _gaddag = GADDAG(self._words)

            x_center = board.get_width() // 2
            y_center = board.get_height() // 2

            direction = Direction.HORIZONTAL

            def _all_words(current_word : list[Letter], current_rack : list[Letter], current_rack_used_index : list[int]):

                word_str = _get_str_letters(current_word)

                if len(current_word) != 0:
                    if self._words.get(word_str):
                        wp = WordPlacement(current_word, current_rack_used_index, x_center, y_center, direction)
                        word_placements_found.add(wp)


                if len(current_rack) == 0:
                    return

                if len(current_word) != 0 and len(_gaddag.starts_with(word_str)) == 0:
                    return

                new_current_rack_used_index = current_rack_used_index + [len(current_word)]

                # extend the word
                _current_rack = current_rack.copy()  # copy for the loop

                for letter in _current_rack:
                    # blank letter, need to check for all possible letters
                    if letter.is_blank():
                        current_rack.remove(letter)
                        for str_letter in self._alphabet:
                            _letter = Letter(str_letter, letter.get_value(), True)

                            new_current_word = current_word + [_letter]

                            _all_words(new_current_word, current_rack, new_current_rack_used_index)

                        # not in loop
                        current_rack.append(letter)

                    else:
                        new_current_word = current_word + [letter]

                        current_rack.remove(letter)
                        _all_words(new_current_word, current_rack, new_current_rack_used_index)
                        current_rack.append(letter)


            _all_words([], rack.get_letters(), [])

        else:
            res = self._run_gen_rec(board, rack.get_letters(), top_anchors, left_anchors)
            word_placements_found.update(res)

        return word_placements_found

    def _run_gen_rec(self, board: Board, rack: list[Letter], top_anchors: list[Coordinate], left_anchors: list[Coordinate]):

        jobs = [(anchor, Direction.VERTICAL) for anchor in top_anchors]
        jobs += [(anchor, Direction.HORIZONTAL) for anchor in left_anchors]

        nb_cpu = min(os.cpu_count(), len(jobs))
        nb_cpu = 1

        # create the tasks (one task for each process)
        tasks_args = [
            (self._words, self._alphabet, board, jobs[i::nb_cpu], rack)
            for i in range(nb_cpu)
        ]

        # create the result set
        result = set()

        with multiprocessing.Pool(nb_cpu) as pool:
            results_iterator = pool.imap_unordered(_starmap_adapter, tasks_args, chunksize=1)
            # Collect results as they become available
            results = [res for res in results_iterator if res]  # Collect non-empty results

            # flatten the result
            for res in results:
                result.update(res)

        return result

    def _get_anchors(self, board: Board) -> tuple[list[Coordinate], list[Coordinate]]:
        """
            This method finds all the anchors on the board. An anchor is a empty tile that is adjacent to a tile with a letter, from the top or the left.
            It returns two lists of tuples that represent the coordinates of the anchors. one from the top and one from the left.

            :param board: The game board
            :type board: Board
            :return: A tuple of two lists of tuples that represent the coordinates of the anchors (top, left)
            :rtype: tuple[list[tuple[int, int]],list[tuple[int, int]]]
        """

        assert isinstance(board, Board), "board must be a Board object"

        anchors_top = []
        anchors_left = []
        for y in range(board.get_height()):
            for x in range(board.get_width()):
                if board.get_tile(x, y).is_empty():
                    if y < board.get_height() - 1 and not board.get_tile(x, y + 1).is_empty():
                        anchors_top.append(Coordinate(x, y))
                    if x < board.get_width() - 1 and not board.get_tile(x + 1, y).is_empty():
                        anchors_left.append(Coordinate(x, y))

        return anchors_top, anchors_left


def _starmap_adapter(args):
    """
        This method is the starmap adapter for the multiprocessing. It will call the _proc_func with the given parameters.

        :param args: The arguments to pass to the _proc_func
        :type args: tuple
        :return: The result of the _proc_func
        :rtype: any
    """

    return _proc_func(*args)


def _proc_func(words: dict, alphabet: list[str], board: Board, jobs: list[tuple[Coordinate, Direction]], rack: list[Letter]):
    """
        This method is the process function that will be run in parallel. It will call the _gen_rec function with the given parameters.

        :param words: The dictionary of words
        :type words: list[str]
        :param alphabet: The alphabet of the game
        :type alphabet: list[str]
        :param board: The game board
        :type board: Board
        :param jobs: The jobs to run by the process
        :type jobs: list[tuple[Coordinate, Direction]]
        :param rack: The rack of the player
        :type rack: list[Letter]

        :return: The result of the all _gen_rec
        :rtype: set[WordPlacement]
    """


    #set ignore broken pipe error
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)


    result = set()

    gi = GlobalInformation(result, GADDAG(words), words, alphabet, board)

    for job in jobs:
        anchor = job[0]
        direction = job[1]

        if direction == Direction.VERTICAL:
            start_word = Coordinate(anchor.x, anchor.y + 1)
            current_prefix = _get_suffix_from_coord(gi.board, start_word, Direction.VERTICAL)
        else:
            start_word = Coordinate(anchor.x + 1, anchor.y)
            current_prefix = _get_suffix_from_coord(gi.board, start_word, Direction.HORIZONTAL)

        # call the _gen_rec function with the given parameters
        print("## DEBUG start _gen_rec on prefix : ", _get_str_letters(current_prefix), "start_word : ", start_word.x, start_word.y, "direction : ", direction)
        _gen_rec(gi, start_word, direction, current_prefix, rack, [])

    return result


# function iterate all the possible starting words from a coord with the rack
def _gen_rec(gi: GlobalInformation, current_start_word: Coordinate, direction: Direction,
             current_prefix: list[Letter], current_rack: list[Letter], current_rack_used_index: list[int]):

    print("DEBUG _gen_rec on prefix : ", _get_str_letters(current_prefix), "start_word : ", current_start_word.x, current_start_word.y, "direction : ", direction)

    word_str = _get_str_letters(current_prefix)

    # check the prefix
    _rec(gi, current_start_word, direction, current_prefix, current_rack, current_rack_used_index, len(current_prefix) - 1)

    # check if we can extend the prefix, because even if this prefix is not a good prefix, extend it, can be a good prefix

    if len(word_str) > 1 and len(gi.gaddag.contains(word_str)) == 0:
        # any word can be formed with this prefix, so it's useless to extend it
        return

    # extend the prefix, calculate the new prefix, new current_start_word, new current_rack and new current_rack_used_index

    x = current_start_word.x
    y = current_start_word.y

    if direction == Direction.HORIZONTAL:
        x -= 1
    if direction == Direction.VERTICAL:
        y -= 1

    # x,y = just before the word, normally empty or out of border
    if not gi.board.is_valid_coordinate(x, y):
        return  # out of border we can't extend the word

    # calculate the next empty tile coord
    # calculate the prefix before the letter we will put
    # so calculate the shift_counter for update all the index in current_rack_used_index
    prefix = []
    shift_counter = 0

    if direction == Direction.HORIZONTAL:
        x -= 1
    if direction == Direction.VERTICAL:
        y -= 1

    while gi.board.is_valid_coordinate(x, y) and not gi.board.get_tile(x, y).is_empty():

        prefix.insert(0, gi.board.get_tile(x, y).get_letter())
        shift_counter += 1

        if direction == Direction.HORIZONTAL:
            x -= 1
        if direction == Direction.VERTICAL:
            y -= 1

    # update the current_start_word
    if direction == Direction.HORIZONTAL:
        new_current_start_word = Coordinate(x + 1, y)  # +1 because x,y is empty or out of border
    else:
        new_current_start_word = Coordinate(x, y + 1)  # +1 because x,y is empty or out of border

    # update the current_rack_used_index
    new_current_rack_used_index = [shift_counter]  # index of the letter we will put
    for index in current_rack_used_index:
        new_current_rack_used_index.append(
            index + shift_counter + 1)  # +1 because shift_counter is the number of letters before the letter we will put

    _current_rack = current_rack.copy()  # copy for the loop

    for letter in _current_rack:
        # blank letter, need to check for all possible letters
        if letter.is_blank():
            current_rack.remove(letter)
            for str_letter in gi.alphabet:
                _letter = Letter(str_letter, letter.get_value(), True)

                new_current_prefix = prefix + [_letter] + current_prefix

                _gen_rec(gi, new_current_start_word, direction, new_current_prefix, current_rack,
                         new_current_rack_used_index)

            # not in loop
            current_rack.append(letter)

        else:
            new_current_prefix = prefix + [letter] + current_prefix

            current_rack.remove(letter)
            _gen_rec(gi, new_current_start_word, direction, new_current_prefix, current_rack,
                     new_current_rack_used_index)
            current_rack.append(letter)


# function to find all the words starting from a sub_word with the board and the rack
# distance must be len(current_word) - 1
# the current_word must be placeable from start_wp_coord
# and after the end of this word placeable must be empty or out of border
def _rec(gi: GlobalInformation, start_wp_coord: Coordinate, direction: Direction, current_word: list[Letter],
         current_rack: list[Letter], rack_used_index: list[int], last_index: int):

    word_str = _get_str_letters(current_word)

    if gi.words.get(word_str):
        wp = WordPlacement(current_word, rack_used_index, start_wp_coord.x, start_wp_coord.y, direction)
        gi.result.add(wp)

    if len(current_rack) == 0:
        return

    # check if we can extend the prefix
    if len(word_str) > 1 and len(gi.gaddag.starts_with(word_str)) == 0:
        return

    ### enlarge the word ###

    x = start_wp_coord.x
    y = start_wp_coord.y

    last_index += 1

    if direction == Direction.HORIZONTAL:
        x += last_index
    if direction == Direction.VERTICAL:
        y += last_index

    # x,y = just after the word
    if not gi.board.is_valid_coordinate(x, y):
        return  # out of border we can't extend the word

    new_rack_used_index = rack_used_index + [last_index]

    ## pre calculate the next empty tile coord ##
    # calculate the suffix after the letter we will put
    # so calculate also the last index

    suffix = []

    if direction == Direction.HORIZONTAL:
        x += 1
    if direction == Direction.VERTICAL:
        y += 1

    while gi.board.is_valid_coordinate(x, y) and not gi.board.get_tile(x, y).is_empty():

        suffix.append(gi.board.get_tile(x, y).get_letter())
        last_index += 1

        if direction == Direction.HORIZONTAL:
            x += 1
        if direction == Direction.VERTICAL:
            y += 1

    _current_rack = current_rack.copy()  # copy for the loop

    for letter in _current_rack:

        # blank letter, need to check for all possible letters
        if letter.is_blank():
            current_rack.remove(letter)
            for str_letter in gi.alphabet:
                _letter = Letter(str_letter, letter.get_value(), True)

                new_current_word = current_word + [_letter] + suffix

                _rec(gi, start_wp_coord, direction, new_current_word, current_rack, new_rack_used_index,
                     last_index)

            # not in loop
            current_rack.append(letter)

        else:
            new_current_word = current_word + [letter] + suffix

            current_rack.remove(letter)
            _rec(gi, start_wp_coord, direction, new_current_word, current_rack, new_rack_used_index, last_index)
            current_rack.append(letter)


def _get_suffix_from_coord(board: Board, coord: Coordinate, direction: Direction) -> list[Letter]:
    """
    This method get the suffix from the coordinate, if across a empty tile, it will fill the tile with the letter in fill_letter, in order

    :param board: The game board
    :type board: Board
    :param coord: The coordinates
    :type coord: Coordinate
    :param direction: The direction
    :type direction: Direction
    :return: The suffix of the word
    """

    assert isinstance(board, Board), "board must be a Board object"
    assert isinstance(coord, Coordinate), "coord must be a Coordinate object"
    assert isinstance(direction, Direction), "direction must be a DIRECTION object"

    suffix = []
    if direction == Direction.HORIZONTAL:
        for x in range(coord.x, board.get_width()):
            tile = board.get_tile(x, coord.y)
            if tile.is_empty():
                break
            else:
                suffix.append(tile.get_letter())
    else:
        for y in range(coord.y, board.get_height()):
            tile = board.get_tile(coord.x, y)
            if tile.is_empty():
                break
            else:
                suffix.append(tile.get_letter())

    return suffix