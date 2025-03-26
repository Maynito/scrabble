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
       available_letters = [letter.get_letter().upper() for letter in rack.get_letters()]
       possible_words = set()


       if len(anchor_squares) == 1:
           x, y = anchor_squares[0]
           for l in available_letters:
               for word in self.gaddag.ends_with(l):
                   if len(word) <= len(available_letters):
                       for i, letter in enumerate(word):
                           if letter.upper() in available_letters:
                               for dx, dy in directions:
                                   start_x, start_y = x - i * dx, y - i * dy
                                   if self._validate_placement(word, start_x, start_y, dx, dy, board, available_letters):
                                       move = self._get_word_move(word, start_x, start_y, dx, dy, letter, "right")
                                       possible_words.add((move, str(word).upper()))
       else:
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
                   if 0 <= adj_x < board.get_width() and 0 <= adj_y < board.get_height() and not board.get_tile(
                           adj_x, adj_y).is_empty():
                       substring = self._get_suffix(board, x, y, dx, dy)
                       for word in self.gaddag.contains(substring):
                           if len(word) > len(substring):
                               start_x, start_y = self._get_start_position(x+(1*dx), y+(1*dy), dx, dy, word, substring)
                               if start_x < 0 or start_y < 0:
                                   continue
                               if self._validate_placement(word, start_x, start_y, dx, dy, board, available_letters):
                                   move = self._get_word_move(word, start_x, start_y, dx, dy, substring, "right")
                                   possible_words.add((move, str(word).upper()))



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
       dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]


       for x in range(board.get_width()):
           for y in range(board.get_height()):
               if board.get_tile(x, y).is_empty():
                   for dx, dy in dirs:
                       if 0 <= x + dx < board.get_width() and 0 <= y + dy < board.get_height() and not board.get_tile(x + dx, y + dy).is_empty():
                           anchor_squares.append((x, y))


       if len(anchor_squares) == 0:
           anchor_squares.append((board.get_width() // 2, board.get_height() // 2))


       return anchor_squares


   def _get_start_position(self, x: int, y: int, dx: int, dy: int, word: str, substring: str) -> tuple[int, int]:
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
           :rtype: tuple[int, int]
       """


       find = False
       start_x, start_y = x, y
       for i in range(len(word)):
           if word[i].upper() == substring[0]:
               find = True
               for j in range(1, len(substring)):
                   if word[i + j].upper() != substring[j]:
                       find = False
                       break


           if find:
               start_x = x - (i*dx)
               start_y = y - (i*dy)
               break


       return start_x, start_y


   def _get_prefix(self, board: Board, x: int, y: int, dx: int, dy: int) -> str:
       """ Get prefix by moving backward from anchor.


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
       """


       prefix = ""
       while 0 <= x - dx < board.get_width() and 0 <= y - dy < board.get_height() and not board.get_tile(x - dx,
                                                                                                         y - dy).is_empty():
           x -= dx
           y -= dy
           prefix = board.get_tile(x, y).get_letter().get_letter() + prefix
       return prefix


   def _get_suffix(self, board: Board, x: int, y: int, dx: int, dy: int) -> str:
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
       while 0 <= x + dx < board.get_width() and 0 <= y + dy < board.get_height() and not board.get_tile(x + dx,
                                                                                                         y + dy).is_empty():
           x += dx
           y += dy
           suffix += board.get_tile(x, y).get_letter().get_letter()
       return suffix


   def _validate_placement(self, word: str, x: int, y: int, dx: int, dy: int, board: Board, available_letters: list[str]) -> bool:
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
           :param prefix_suffix: The prefix or suffix of the word
           :type prefix_suffix: str
           :param part: The part of the word (left or right)
           :type part: str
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
       for letter in word:
           if not board.get_tile(x, y).is_empty() and board.get_tile(x, y).get_letter().get_letter() != letter:
               return False
           if board.get_tile(x, y).is_empty():
               if letter not in new_available_letters:
                   if new_available_letters.count('') > 0:
                       new_available_letters.remove('')
                   else:
                       return False
               else:
                   new_available_letters.remove(letter)
           x += dx
           y += dy


       return True


   def _get_word_move(self, word: str, x: int, y: int, dx: int, dy: int, prefix_suffix: str, left_right: str) -> str:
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
           :param prefix_suffix: The prefix or suffix of the word
           :type prefix_suffix: str
           :param left_right: The part of the word (left or right)
           :type left_right: str
           :return: The move where the word will be placed
           :rtype: str
       """


       builder = []


       if dx == 1:
           if left_right == "left":
               builder.append(str(chr(y + 97)))
               builder.append(str(x - len(str(prefix_suffix))))
               builder.append("h")
           elif left_right == "right":
               builder.append(str(chr(y + 97)))
               builder.append(str(x))
               builder.append("h")
       elif dy == 1:
           if left_right == "left":
               builder.append(str(chr(y + 97 - len(str(prefix_suffix)))))
               builder.append(str(x))
               builder.append("v")
           elif left_right == "right":
               builder.append(str(chr(y + 97)))
               builder.append(str(x))
               builder.append("v")


       return ''.join(builder)
