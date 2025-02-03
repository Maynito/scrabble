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

from scrabble.Communication.Request.StartGame import StartGame


def test_gamemode():
    """Test the game mode class."""
    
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
    i |_|_|_|_|_|_|_|_|_|_|_|_|A|_|_|
    j |_|_|_|_|_|_|_|_|_|_|_|_|T|_|_|
    k |_|_|_|_|_|_|_|_|_|_|_|_|E|_|_|
    l |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    m |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    n |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    o |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
    
    >> h8h SAUSAGE
    >> c13v AGGREGATE
    >> c15v ONIONS
    >> d11h ARGON
    >> f12h TRIO
    """
    
    board = Board(15, 15)
    player = Player(0, "player", Rack([]), 0)
    player2 = Player(1, "player2", Rack([]), 0)
    bag = BagOfLetters([])
    dictionary = Dictionary()

    game = Game(board, [player, player2], bag, dictionary)
    # put all words on the board
    
    #todo all tests
    
    #todo _is_word_valid
    """
    check a valid word
    and compare with the score of the word returned by the function
    
    check a invalid word
    and compare with the score of the word returned by the function 
    should return -1
    """
    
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