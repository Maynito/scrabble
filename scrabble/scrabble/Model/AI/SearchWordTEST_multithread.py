import os
import multiprocessing
import pickle
from gaddag import GADDAG
from copy import deepcopy

from scrabble.Model.Dictionary import Dictionary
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
    def __init__(self, result : set[WordPlacement], gaddag, dictionary : Dictionary, alphabet : list[str], board : Board):
        self.result = result
        self.gaddag = gaddag
        self.dictionary = dictionary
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

    def __init__(self, dictionary: Dictionary):
        """
           Constructor method

           :param dictionary: The dictionary of words
           :type dictionary: Dictionary
        """

        assert isinstance(dictionary, Dictionary), "dictionary must be a Dictionary"

        #self._gaddag = GADDAG(dictionary.get_dict())
        self._dict = dictionary
        self._alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N",
                          "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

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

        # if first turn, we need to place the first word in the center of the board
        if board.is_blank():

            x_center = board.get_width() // 2
            y_center = board.get_height() // 2

            top_anchors = [Coordinate(x_center, y_center - 1)]
            left_anchors = [Coordinate(x_center - 1, y_center)]

            #we need to place the first letter in the center of the board

            rack_letter = rack.get_letters()
            _rack_letter = deepcopy(rack_letter) # copy for the loop
            for letter in _rack_letter :

                if letter.is_blank():
                    rack_letter.remove(letter)
                    for str_letter in self._alphabet:
                        _letter = Letter(str_letter, letter.get_value(), True)

                        board.fill_tile(x_center, y_center, _letter)
                        res = self._run_gen_rec(board, rack_letter, top_anchors, left_anchors, [0])
                        word_placements_found.update(res)
                        board.fill_tile(x_center, y_center, None)

                    # not in loop
                    rack_letter.append(letter)

                else:
                    board.fill_tile(x_center, y_center, letter)
                    rack_letter.remove(letter)
                    res = self._run_gen_rec(board, rack_letter, top_anchors, left_anchors, [0])
                    word_placements_found.update(res)
                    board.fill_tile(x_center, y_center, None)
                    rack_letter.append(letter)

        else:
            res = self._run_gen_rec(board, rack.get_letters(), top_anchors, left_anchors, [])
            word_placements_found.update(res)


        return word_placements_found

    def _run_gen_rec(self, board: Board, rack: list[Letter], top_anchors: list[Coordinate], left_anchors: list[Coordinate], rack_used_index: list[int]):

        nb_jobs = [(anchor, Direction.VERTICAL) for anchor in top_anchors]
        nb_jobs += [(anchor, Direction.HORIZONTAL) for anchor in left_anchors]


        #debug check pickle
        pickle.dumps(self._dict)
        pickle.dumps(self._alphabet)
        pickle.dumps(board)
        pickle.dumps(nb_jobs)
        pickle.dumps(rack)
        pickle.dumps(rack_used_index)

        tasks_args = [
            (deepcopy(self._dict), deepcopy(self._alphabet), deepcopy(board), job, deepcopy(rack), deepcopy(rack_used_index)) for job in nb_jobs
        ]
        result = set()

        with multiprocessing.Pool(processes=os.cpu_count()) as pool:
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
                if board.get_tile(y, x).is_empty():
                    if y < board.get_width() - 1 and not board.get_tile(y + 1, x).is_empty() :
                        anchors_top.append(Coordinate(x, y))
                    if x < board.get_width() - 1 and not board.get_tile(y, x + 1).is_empty() :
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


def _proc_func(dictionary : Dictionary, alphabet : list[str], board : Board , job: tuple[Coordinate, Direction], rack: list[Letter], rack_used_index: list[int]):
    """
        This method is the process function that will be run in parallel. It will call the _gen_rec function with the given parameters.

        :
        :param job: The job to run
        :type job: tuple[Coordinate, Direction]
        :param rack: The rack of the player
        :type rack: list[Letter]
        :param rack_used_index: The index of the letters used in the rack
        :type rack_used_index: list[int]
    """

    result = set()

    gi = GlobalInformation(result, GADDAG(dictionary.get_dict()), dictionary, alphabet, board)


    anchor = job[0]
    direction = job[1]

    if direction == Direction.VERTICAL:
        start_word = Coordinate(anchor.x, anchor.y + 1)
        current_prefix = _get_suffixe_from_coord(gi.board, start_word, Direction.VERTICAL, [])
    else:
        start_word = Coordinate(anchor.x + 1, anchor.y)
        current_prefix = _get_suffixe_from_coord(gi.board, start_word, Direction.HORIZONTAL, [])

    # call the _gen_rec function with the given parameters
    _gen_rec(gi, start_word, direction, current_prefix, rack, rack_used_index)

    return result



# function iterate all the possible starting words from a coord with the rack
def _gen_rec(gi : GlobalInformation, current_start_word: Coordinate, direction: Direction,
             current_prefixe: list[Letter], current_rack: list[Letter], current_rack_used_index: list[int]):

    # IF it's a good prefixe, we need to call _rec, for extend the word and find all word_placements
    if len(gi.gaddag.starts_with(_get_str_letters(current_prefixe))) != 0:
        _rec(gi, current_start_word, direction, current_prefixe, current_rack, current_rack_used_index, len(current_prefixe) - 1)

    # check if we can extend the prefixe, because even if this prefixe is not a good prefixe, extend it, can be a good prefixe

    if len(gi.gaddag.contains(_get_str_letters(current_prefixe))) == 0:
        # any word can be formed with this prefixe, so it's useless to extend it
        return

    # extend the prefixe, calculate the new prefixe, new current_start_word, new current_rack and new current_rack_used_index

    x = current_start_word.x
    y = current_start_word.y

    if direction == Direction.HORIZONTAL:
        x -= 1
    if direction == Direction.VERTICAL:
        y -= 1

    #x,y = just before the word, normally empty or out of border
    if not gi.board.is_valid_coordinate(x, y):
        return # out of border we can't extend the word

    # calculate the next empty tile coord
    # calculate the prefixe before the letter we will put
    # so calculate the shift_counter for update all the index in current_rack_used_index
    prefixe = []
    shift_counter = 0

    if direction == Direction.HORIZONTAL:
        x -= 1
    if direction == Direction.VERTICAL:
        y -= 1

    while gi.board.is_valid_coordinate(x, y) and not gi.board.get_tile(x, y).is_empty():

        prefixe.insert(0, gi.board.get_tile(x, y).get_letter())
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
    new_current_rack_used_index = [shift_counter] # index of the letter we will put
    for index in current_rack_used_index:
        new_current_rack_used_index.append(index + shift_counter + 1) # +1 because shift_counter is the number of letters before the letter we will put


    _current_rack = deepcopy(current_rack)  # copy for the loop

    for letter in _current_rack:
        # blank letter, need to check for all possible letters
        if letter.is_blank():
            current_rack.remove(letter)
            for str_letter in gi.alphabet:
                _letter = Letter(str_letter, letter.get_value(), True)

                new_current_prefixe = prefixe + [_letter] + current_prefixe

                _gen_rec(gi, new_current_start_word, direction, new_current_prefixe, current_rack,
                              new_current_rack_used_index)

            # not in loop
            current_rack.append(letter)

        else:
            new_current_prefixe = prefixe + [letter] + current_prefixe

            current_rack.remove(letter)
            _gen_rec(gi, new_current_start_word, direction, new_current_prefixe, current_rack,
                          new_current_rack_used_index)
            current_rack.append(letter)






# function to find all the words starting from a sub_word with the board and the rack
# distance must be len(current_word) - 1
# the current_word must be placeable from start_wp_coord
# and after the end of this word placeable must be empty or out of border
def _rec(gi : GlobalInformation, start_wp_coord: Coordinate, direction: Direction, current_word: list[Letter],
         current_rack: list[Letter], rack_used_index: list[int], last_index: int):

    if gi.dictionary.is_word_in(_get_str_letters(current_word)):
        wp = WordPlacement(current_word, rack_used_index, start_wp_coord.x, start_wp_coord.y, direction)
        gi.result.add(wp)

    if len(current_rack) == 0:
        return

    # _gen_rec already check if the prefixe is a good prefixe
    # if len(self._gaddag.starts_with(_get_str_letters(current_word))) == 0:
    #     # any word can be formed with this prefixe, so it's useless to extend it
    #     return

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
        return # out of border we can't extend the word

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


    _current_rack = deepcopy(current_rack)  # copy for the loop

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


def _get_suffixe_from_coord(board: Board, coord: Coordinate, direction: Direction,
                            fill_letter: list[Letter]) -> list[Letter]:
    """
    This method get the suffixe from the coordinate, if across a empty tile, it will fill the tile with the letter in fill_letter, in order

    :param board: The game board
    :type board: Board
    :param coord: The coordinates
    :type coord: Coordinate
    :param direction: The direction
    :type direction: Direction
    :param fill_letter: The letter to fill the tile with
    :type fill_letter: list[Letter]
    :return: The suffixe of the word
    """

    assert isinstance(board, Board), "board must be a Board object"
    assert isinstance(coord, Coordinate), "coord must be a Coordinate object"
    assert isinstance(direction, Direction), "direction must be a DIRECTION object"
    assert isinstance(fill_letter, list), "fill_letter must be a list"

    suffixe = []
    fill_letters_index = 0
    if direction == Direction.HORIZONTAL:
        for x in range(coord.x, board.get_width()):
            tile = board.get_tile(x, coord.y)
            if tile.is_empty():
                if len(fill_letter) > fill_letters_index:
                    suffixe.append(fill_letter[fill_letters_index])
                    fill_letters_index += 1
                else:
                    break
            else:
                suffixe.append(tile.get_letter())
    else:
        for y in range(coord.y, board.get_height()):
            tile = board.get_tile(coord.x, y)
            if tile is None or tile.is_empty():
                if len(fill_letter) > fill_letters_index:
                    suffixe.append(fill_letter[fill_letters_index])
                    fill_letters_index += 1
                else:
                    break
            else:
                suffixe.append(tile.get_letter())

    return suffixe

def _get_prefixe_from_coord(board: Board, coord: Coordinate, direction: Direction,
                            fill_letter: list[Letter]) -> list[Letter]:
    """
    This method gets the prefix from the coordinate. If across an empty tile, it will fill the tile with the letter in fill_letter, in order.

    :param board: The game board
    :type board: Board
    :param coord: The coordinates
    :type coord: Coordinate
    :param direction: The direction
    :type direction: Direction
    :param fill_letter: The letter to fill the tile with
    :type fill_letter: list[Letter]
    :return: The prefix of the word
    """

    assert isinstance(board, Board), "board must be a Board object"
    assert isinstance(coord, Coordinate), "coord must be a Coordinate object"
    assert isinstance(direction, Direction), "direction must be a DIRECTION object"
    assert isinstance(fill_letter, list), "fill_letter must be a list"

    prefix = []
    fill_letters_index = 0
    if direction == Direction.HORIZONTAL:
        for x in range(coord.x, -1, -1):
            tile = board.get_tile(x, coord.y)
            if tile.is_empty():
                if len(fill_letter) > fill_letters_index:
                    prefix.insert(0, fill_letter[fill_letters_index])
                    fill_letters_index += 1
                else:
                    break
            else:
                prefix.insert(0, tile.get_letter())
    else:
        for y in range(coord.y, -1, -1):
            tile = board.get_tile(coord.x, y)
            if tile is None or tile.is_empty():
                if len(fill_letter) > fill_letters_index:
                    prefix.insert(0, fill_letter[fill_letters_index])
                    fill_letters_index += 1
                else:
                    break
            else:
                prefix.insert(0, tile.get_letter())

    return prefix