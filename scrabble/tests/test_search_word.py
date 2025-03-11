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
      0 a |_|_|_|_|_|_|_|_|_|_|_|
      1 b |_|_|_|_|_|_|_|_|_|_|_|
      2 c |_|_|_|_|_|_|_|_|_|_|_|
      3 d |_|_|_|_|_|H|_|_|_|_|_|
      4 e |_|_|_|C|_|E|_|_|_|_|_|
      5 f |_|_|B|A|L|L|_|_|_|_|_|
      6 g |_|_|_|L|_|L|_|_|_|_|_|
      7 h |_|_|_|L|_|_|_|_|_|_|_|
      8 i |_|_|_|_|_|_|_|_|_|_|_|
      9 j |_|_|_|_|_|_|_|_|_|_|_|
      0 k |_|_|_|_|_|_|_|_|_|_|_|
        
    """

    board = Board(11,11)

    for i in range(11):
        for j in range(11):
            board.set_tile(i,j,Tile(None,0))

    board.set_tile(5,3,Tile(Letter("H",4),3))
    board.set_tile(5,4,Tile(Letter("E",1),3))
    board.set_tile(5,5,Tile(Letter("L",1),3))
    board.set_tile(5,6,Tile(Letter("L",1),3))

    board.set_tile(2, 5, Tile(Letter("B", 3), 1))
    board.set_tile(3, 5, Tile(Letter("A", 1), 1))
    board.set_tile(4, 5, Tile(Letter("L", 1), 1))

    board.set_tile(3, 4 , Tile(Letter("C", 3), 1))
    board.set_tile(3, 6 , Tile(Letter("L", 1), 1))
    board.set_tile(3, 7 , Tile(Letter("L", 1), 1))


    dictionary = Dictionary()
    search_word = SearchWord(dictionary.get_dict())

    rack = Rack([Letter("O", 1)])

    find_words = search_word.find_possible_words(rack, board)
    print("avec qu'un O")
    print(find_words)

    rack.add(Letter("O", 1))
    find_words = search_word.find_possible_words(rack, board)
    print("avec deux O")
    print(find_words)
    assert  find_words == {('f2v', 'BOO'), ('g5h', 'LOO'), ('e4h', 'OE'), ('d5h', 'HO'), ('h3h', 'LO'), ('d4h', 'OH'), ('d3h', 'OOH'), ('f4v', 'LO'), ('h3h', 'LOO'), ('g3h', 'LO'), ('d5v', 'HELLO'), ('f4v', 'LOO'), ('g5h', 'LO'), ('f2v', 'BO')}

    rack.add(Letter("S", 1))
    find_words = search_word.find_possible_words(rack, board)
    print(find_words)

    rack.add(Letter("T", 1))
    rack.add(Letter("R", 1))
    rack.add(Letter("L", 1))
    rack.add(Letter("L", 1))
    rack.add(Letter("Y", 1))
    rack.add(Letter("A", 1))
    find_words = search_word.find_possible_words(rack, board)
    print(find_words)
    #assert False

    # tests all word possible with rack
    rack = Rack([Letter("O", 1), Letter("L", 1), Letter("L", 1), Letter("H", 1), Letter("E", 1)])

    words = search_word.get_all_words_from_rack(rack)
    assert {'HE', 'ELL', 'HELO', 'LO', 'EH', 'HELL', 'HOE', 'EL', 'OLE', 'OH', 'HELLO', 'OE', 'HO', 'HOLE'} == words

    rack = Rack([Letter("E", 1), Letter("B", 1), Letter("E", 1)])

    words = search_word.get_all_words_from_rack(rack)
    assert {'BE', 'BEE'} == words

    rack = Rack([Letter("W", 1), Letter("X", 1), Letter("C", 1), Letter("V", 1), Letter("B", 1), Letter("N", 1)])

    words = search_word.get_all_words_from_rack(rack)
    assert set() == words
