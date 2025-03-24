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

    dictionary = Dictionary()
    search_word = SearchWord(dictionary.get_dict())

    rack = Rack([Letter("T", 1)])
    rack.add(Letter("U", 1))
    rack.add(Letter("V", 1))
    rack.add(Letter("W", 1))
    rack.add(Letter("X", 1))
    rack.add(Letter("Y", 1))
    rack.add(Letter("Z", 1))
    find_words = search_word.find_possible_words(rack, board)
    assert find_words == {('h6h', 'YUTZ'), ('f7v', 'YUTZ'), ('h6h', 'TUX'), ('g7v', 'UT'), ('f7v', 'TUX'), ('h4h', 'YUTZ'), ('h7v', 'UT'), ('h5h', 'YUTZ'), ('g7v', 'XU'), ('h7h', 'UT'), ('g7v', 'YUTZ'), ('h7v', 'XU'), ('h5h', 'TUX'), ('e7v', 'YUTZ'), ('h7h', 'XU'), ('h7v', 'YUTZ'), ('h6h', 'UT'), ('g7v', 'TUX'), ('h7h', 'YUTZ'), ('h7v', 'TUX'), ('h6h', 'XU'), ('h7h', 'TUX')}

    """
           0 1 2 3 4 5 6 7 8 9 0 1 2 3 4
      0 a |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      1 b |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      2 c |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      3 d |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
      4 e |_|_|_|_|_|_|H|O|R|A|S|_|_|_|_|
      5 f |_|_|_|_|C|_|E|_|_|_|_|_|_|_|_|
      6 g |_|_|_|B|A|L|L|_|_|_|_|_|_|_|_|
      7 h |_|_|_|_|L|_|L|_|_|_|_|_|_|_|_|
      8 i |_|_|_|_|L|_|_|_|_|_|_|_|_|_|_|
      9 j |_|_|_|_|A|_|_|_|_|_|_|_|_|_|_|
      0 k |_|_|_|_|L|_|_|_|_|_|_|_|_|_|_|
      1 l |_|_|_|_|O|_|_|_|_|_|_|_|_|_|_|
      2 m |_|_|_|_|O|_|_|_|_|_|_|_|_|_|_|
      3 n |_|_|_|_|S|_|_|_|_|_|_|_|_|_|_|
      4 o |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
        
    """

    game_mode = ClassicGameMode()
    start_game = StartGame()
    game = game_mode.init_game(start_game)
    board = game.get_board()

    board.get_tile(6,4).set_letter(Letter("H", 1))
    board.get_tile(6,5).set_letter(Letter("E", 1))
    board.get_tile(6,6).set_letter(Letter("L", 1))
    board.get_tile(6,7).set_letter(Letter("L", 1))

    board.get_tile(7,4).set_letter(Letter("O", 1))
    board.get_tile(8,4).set_letter(Letter("R", 1))
    board.get_tile(9,4).set_letter(Letter("A", 1))
    board.get_tile(10,4).set_letter(Letter("S", 1))

    board.get_tile(4,5).set_letter(Letter("C", 1))
    board.get_tile(4,6).set_letter(Letter("A", 1))
    board.get_tile(4,7).set_letter(Letter("L", 1))
    board.get_tile(4,8).set_letter(Letter("L", 1))
    board.get_tile(4,9).set_letter(Letter("A", 1))
    board.get_tile(4,10).set_letter(Letter("L", 1))
    board.get_tile(4, 11).set_letter(Letter("O", 1))
    board.get_tile(4, 12).set_letter(Letter("O", 1))
    board.get_tile(4, 13).set_letter(Letter("S", 1))

    board.get_tile(3,6).set_letter(Letter("B", 1))
    board.get_tile(5,6).set_letter(Letter("L", 1))


    dictionary = Dictionary()
    search_word = SearchWord(dictionary.get_dict())

    rack = Rack([Letter("O", 1, False)])
    rack.add(Letter("A", 1))
    find_words = search_word.find_possible_words(rack, board)
    assert  find_words == {('i4h', 'LA'), ('g3v', 'BA'), ('c8v', 'OAR'), ('i3h', 'AL'), ('k4h', 'LO'), ('j3h', 'AA'), ('h3h', 'AL'), ('h6h', 'LA'), ('f5v', 'AL'), ('d9v', 'AA'), ('i4h', 'LO'), ('e9v', 'AA'), ('d8v', 'OR'), ('g5v', 'LA'), ('h6h', 'LO'), ('f5h', 'AE'), ('g3v', 'BO'), ('n3h', 'AS'), ('d10v', 'AS'), ('g5v', 'LO'), ('e10v', 'SO'), ('k4h', 'LA'), ('n3h', 'OS'), ('d8v', 'AR'), ('d10v', 'OS'), ('g3v', 'BOA'), ('k3h', 'AL'), ('h4h', 'LA'), ('h5h', 'AL'), ('e6v', 'HELLO'), ('n4h', 'SO'), ('j4h', 'AA'), ('f5h', 'OE'), ('f3v', 'AB'), ('h4h', 'LO')}

    rack.add(Letter("S", 1))
    rack.add(Letter("R", 1))
    rack.add(Letter("", 1, True))
    rack.add(Letter("Y", 1))
    rack.add(Letter("A", 1))
    #find_words = search_word.find_possible_words(rack, board)

    #print(find_words)
    #print(len(find_words))
    #assert False
