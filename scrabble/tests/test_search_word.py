from scrabble.Model.Board import Board
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter
from scrabble.Model.AI.SearchWord import SearchWord
from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Game import Game
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.Board import Board
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile
from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Direction import Direction

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame


def test_search_word():
    """Test the search word module."""

    """
           0 1 2 3 4 5 6 7 8 9 0 1 2 3 4
      0 a |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      1 b |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      2 c |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      3 d |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      4 e |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      5 f |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      6 g |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      7 h |_|_|_|_|_|_|_|#|_|_|_|_|_|_|_|
      8 i |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      9 j |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      0 k |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      1 l |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      2 m |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      3 n |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      4 o |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|

    """

    game_mode = ClassicGameMode()
    start_game = StartGame()
    game = game_mode.init_game(start_game)
    board = game.get_board()

    dictionary = {"SORRY": True, "HORSE": True, "OR": True, "SRYOAA": True}
    search_word = SearchWord(dictionary)

    rack = Rack([Letter("S", 1, ),
                 Letter("R", 1),
                 Letter("Y", 1),
                 Letter("O", 1),
                 Letter("?", 1, True), ])
    find_words = search_word.find_possible_words(rack, board)
    assert find_words == {('d7v', 'SORRY'),
                          ('e7v', 'SORRY'),
                          ('f7v', 'SORRY'),
                          ('g7v', 'SORRY'),
                          ('h7v', 'SORRY'),
                          ################
                          ('h3h', 'SORRY'),
                          ('h4h', 'SORRY'),
                          ('h5h', 'SORRY'),
                          ('h6h', 'SORRY'),
                          ('h7h', 'SORRY'),
                          ################
                          ('g7v', 'OR'),
                          ('h7v', 'OR'),
                          ('h6h', 'OR'),
                          ('h7h', 'OR')}

    """
           0 1 2 3 4 5 6 7 8 9 0 1 2 3 4
      0 a |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      1 b |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      2 c |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      3 d |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      4 e |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      5 f |_|_|_|_|_|_|C|H|A|T|_|_|_|_|_|
      6 g |_|_|_|_|_|_|_|E|_|A|_|_|_|_|_|
      7 h |_|_|_|_|_|_|_|L|_|X|_|_|_|_|_|
      8 i |_|_|_|_|_|_|_|L|_|I|_|_|_|_|_|
      9 j |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      0 k |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      1 l |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      2 m |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      3 n |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      4 o |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|

    """

    game_mode = ClassicGameMode()
    start_game = StartGame()
    game = game_mode.init_game(start_game)
    board = game.get_board()

    board.get_tile(7, 5).set_letter(Letter("H", 1))
    board.get_tile(7, 6).set_letter(Letter("E", 1))
    board.get_tile(7, 7).set_letter(Letter("L", 1))
    board.get_tile(7, 8).set_letter(Letter("L", 1))

    board.get_tile(6, 5).set_letter(Letter("C", 1))
    board.get_tile(8, 5).set_letter(Letter("A", 1))
    board.get_tile(9, 5).set_letter(Letter("T", 1))

    board.get_tile(9, 6).set_letter(Letter("A", 1))
    board.get_tile(9, 7).set_letter(Letter("X", 1))
    board.get_tile(9, 8).set_letter(Letter("I", 1))

    dictionary = {"HELLO": True, "WORLD": True, "HELLS": True, "ROCKETCHAT": True, "LOITER": True, "RACKHELL": True,
                  "SHELL": True, "EL": True, "LE": True, "LEI": True, "LAXI": True}
    dictionary_perf = Dictionary()
    search_word = SearchWord(dictionary)

    rack = Rack([Letter("?", 1, True),
                 Letter("R", 1),
                 Letter("C", 1),
                 Letter("K", 1),
                 Letter("E", 1),
                 Letter("T", 1),
                 Letter("I", 1), ])

    find_words = search_word.find_possible_words(rack, board)
    for word in find_words:
        print(word)
    assert find_words == {('f7v', 'HELLO'),
                          ('f7v', 'HELLS'),
                          ('f0h', 'ROCKETCHAT'),
                          ('i7h', 'LOITER'),
                          ('b7v', 'RACKHELL'),
                          ('e7v', 'SHELL'),
                          ('g7h', 'EL'),
                          ('i6h', 'EL'),
                          ('h6h', 'EL'),
                          ('g6h', 'LE'),
                          ('h7h', 'LE'),
                          ('i7h', 'LE'),
                          ('i7h', 'LEI'),
                          ('h7h', 'LAXI'),
                          ('g6h', 'LEI')}
