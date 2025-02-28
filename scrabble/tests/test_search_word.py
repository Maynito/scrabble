from scrabble.Model.Board import Board
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter
from scrabble.Model.AI.SearchWord import SearchWord
from scrabble.Model.Dictionary import Dictionary

def test_search_word():
    """Test the search word module."""

    """
           0 1 2 3 4 5 6 7 8 9 0
        a |_|_|_|_|_|_|_|_|_|_|_|
        b |_|_|_|_|_|_|_|_|_|_|_|
        c |_|_|_|_|_|_|_|_|_|_|_|
        d |_|_|_|_|_|H|_|_|_|_|_|
        e |_|_|_|_|_|E|_|_|_|_|_|
        f |_|_|_|_|_|L|_|_|_|_|_|
        g |_|_|_|_|_|L|_|_|_|_|_|
        h |_|_|_|_|_|_|_|_|_|_|_|
        i |_|_|_|_|_|_|_|_|_|_|_|
        j |_|_|_|_|_|_|_|_|_|_|_|
        k |_|_|_|_|_|_|_|_|_|_|_|
        
    """

    board = Board(11,11)

    for i in range(11):
        for j in range(11):
            board.set_tile(i,j,Tile(None,0))

    board.set_tile(5,3,Tile(Letter("H",4),3))
    board.set_tile(5,4,Tile(Letter("E",1),3))
    board.set_tile(5,5,Tile(Letter("L",1),3))
    board.set_tile(5,6,Tile(Letter("L",1),3))




    # tests all word possible with rack

    rack = Rack([Letter("O", 1), Letter("L", 1), Letter("L", 1), Letter("H", 1), Letter("E", 1)])

    dictionary = Dictionary()
    search_word = SearchWord(dictionary.get_dict())
    assert search_word.find_possible_words(rack, board) == set() #todo implemented yet

    words = search_word.get_all_words_from_rack(rack)
    assert {'HE', 'ELL', 'HELO', 'LO', 'EH', 'HELL', 'HOE', 'EL', 'OLE', 'OH', 'HELLO', 'OE', 'HO', 'HOLE'} == words

    rack = Rack([Letter("E", 1), Letter("B", 1), Letter("E", 1)])

    words = search_word.get_all_words_from_rack(rack)
    assert {'BE', 'BEE'} == words

    rack = Rack([Letter("W", 1), Letter("X", 1), Letter("C", 1), Letter("V", 1), Letter("B", 1), Letter("N", 1)])

    words = search_word.get_all_words_from_rack(rack)
    assert set() == words