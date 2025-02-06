from abc import ABC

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
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Direction import Direction

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame


def test_gamemode():
    """Test the game mode class."""
    test_all_unction_of_is_word_valid()

    
    
    
    
    
    
    
    
    
    
    
    
def test_all_unction_of_is_word_valid():
    """Test all function of is_valid_word."""
    
    """
                        -----*10-----
       1 2 3 4 5 6 7 8 9 0 1 2 3 4 5   ( -1 for indice )
    a |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    b |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    c |_|_|_|_|_|_|_|_|_|_|_|_|A|_|O|
    d |_|_|_|_|_|_|_|_|_|_|A|R|G|O|N|
    e |_|_|_|_|_|_|_|_|_|_|_|_|G|_|I|
    f |_|_|_|_|_|_|_|_|_|_|_|T|R|I|O|
    g |_|_|_|_|_|_|_|_|_|_|_|_|E|_|N|
    h |_|_|_|_|_|_|_|S|A|U|S|A|G|E|S|
    i |_|_|_|_|_|_|_|_|A|_|_|_|A|_|_|
    j |_|_|_|_|_|_|_|_|_|_|_|_|T|_|_|
    k |_|_|_|_|_|_|_|_|_|_|_|_|E|_|_|
    l |_|_|_|_|_|_|_|_|_|C|A|T|S|_|_|
    m |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    n |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    o |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    
    >> h8h SAUSAGE
    >> c15v ONIONS
    >> d11h ARGON
    >> f12h TRIO
    >> c13v AGGREGATE
    >> l10h CATS
    """
    board = Board(15, 15)
    
    for i in range(15):
        for j in range(15):
            board.set_tile(i, j, Tile())
    
    player = Player(0, "player", Rack([]), 0)
    player2 = Player(1, "player2", Rack([]), 0)
    bag = BagOfLetters([])
    dictionary = Dictionary()

    game = Game(board, [player, player2], bag, dictionary)
    
    gamemode = ClassicGameMode()
    
    #todo all tests
    
    # Test _is_word_valid
    # test _get_entire_score_word
    
    actionPlacement = WordPlacement("sausage", 7, 7, Direction.HORIZONTAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 7
    
    board.fill_tile(7, 7, Letter('s', 1))
    board.fill_tile(8, 7, Letter('a', 1))
    board.fill_tile(9, 7, Letter('u', 1))
    board.fill_tile(10, 7, Letter('s', 1))
    board.fill_tile(11, 7, Letter('a', 1))
    board.fill_tile(12, 7, Letter('g', 1))
    board.fill_tile(13, 7, Letter('e', 1))
    
    actionPlacement = WordPlacement("onions", 14, 2, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 14
    
    board.fill_tile(14, 2, Letter('o', 1))
    board.fill_tile(14, 3, Letter('n', 1))
    board.fill_tile(14, 4, Letter('i', 1))
    board.fill_tile(14, 5, Letter('o', 1))
    board.fill_tile(14, 6, Letter('n', 1))
    board.fill_tile(14, 7, Letter('s', 1))
    
    actionPlacement = WordPlacement("aa", 8, 7, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 2
    
    board.fill_tile(8, 8, Letter('a', 1))
    
    actionPlacement = WordPlacement("argon", 10, 3, Direction.HORIZONTAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 5
    
    board.fill_tile(10, 3, Letter('a', 1))
    board.fill_tile(11, 3, Letter('r', 1))
    board.fill_tile(12, 3, Letter('g', 1))
    board.fill_tile(13, 3, Letter('o', 1))
    
    actionPlacement = WordPlacement("trio", 11, 5, Direction.HORIZONTAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 4
    
    board.fill_tile(11, 5, Letter('t', 1))
    board.fill_tile(12, 5, Letter('r', 1))
    board.fill_tile(13, 5, Letter('i', 1))
    
    actionPlacement = WordPlacement("aggregate", 12, 2, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 9
    
    board.fill_tile(12, 2, Letter('a', 1))
    board.fill_tile(12, 4, Letter('g', 1))
    board.fill_tile(12, 6, Letter('e', 1))
    board.fill_tile(12, 8, Letter('a', 1))
    board.fill_tile(12, 9, Letter('t', 1))
    board.fill_tile(12, 10, Letter('e', 1))
    
    actionPlacement = WordPlacement("cats", 9, 11, Direction.HORIZONTAL)
    assert gamemode._is_word_valid(actionPlacement, game) == True
    assert gamemode._get_entire_score_word(actionPlacement, game) == 14
    
    board.fill_tile(9, 11, Letter('c', 1))
    board.fill_tile(10, 11, Letter('a', 1))
    board.fill_tile(11, 11, Letter('t', 1))
    board.fill_tile(12, 11, Letter('s', 1))

    actionPlacement = WordPlacement("dsfsqfqs", 2, 13, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == False

    actionPlacement = WordPlacement("GSQFQSFDQSF", 2, 13, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == False

    actionPlacement = WordPlacement("495454151", 2, 13, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == False
    
    actionPlacement = WordPlacement("onions", 35, 15, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == False
    
    actionPlacement = WordPlacement("onions", 14, 35, Direction.VERTICAL)
    assert gamemode._is_word_valid(actionPlacement, game) == False
    
    #todo _get_all_word_created
    # check word ONIONS
    """
    word = "ONIONS"
    
    real_word_created = [
        # ARGON
        [
            board.get_tile(3, 10),
            board.get_tile(3, 11),
            board.get_tile(3, 12),
            board.get_tile(3, 13),
            board.get_tile(3, 14),
        ],
        # TRIO
        [
            board.get_tile(5, 11),
            board.get_tile(5, 12),
            board.get_tile(5, 13),
            board.get_tile(5, 14),
        ],
        # SAUSAGES
        [
            board.get_tile(7, 7),
            board.get_tile(7, 8),
            board.get_tile(7, 9),
            board.get_tile(7, 10),
            board.get_tile(7, 11),
            board.get_tile(7, 12),
            board.get_tile(7, 13),
            board.get_tile(7, 14),
        ]
    ]
    
    check_word_created = game._get_all_word_created(3, 14, Direction.VERTICAL, len(word), board)
    
    assert real_word_created == check_word_created
    """
    
    #todo _get_adjacent_word
    """
    check Tile h8h
    should return []
    
    check Tile h13h
    should return all tiles of AGGREGATE
    """
    
    #todo _get_word_score
    """
    check differents words
    """
    
    #todo _list_of_tile_to_word
    """
    give a list of tiles
    should return a string
    compare with the real word
    """
    