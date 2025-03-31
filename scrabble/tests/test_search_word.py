
from scrabble.Model.AI.SearchWord import SearchWord


from scrabble.Model.Letter import Letter

from scrabble.Model.Rack import Rack

from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.Action.WordPlacement import WordPlacement

from scrabble.Model.Action.Direction import Direction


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
                 Letter("Y", 20),
                 Letter("O", 1),
                 Letter("?", 0, True), ])

    wp_sorry_73v = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 3, Direction.VERTICAL)
    wp_sorry_74v = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 4, Direction.VERTICAL)
    wp_sorry_75v = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 5, Direction.VERTICAL)
    wp_sorry_76v = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 6, Direction.VERTICAL)
    wp_sorry_77v = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 7, Direction.VERTICAL)

    wp_sorry_37h = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 3, 7, Direction.HORIZONTAL)
    wp_sorry_47h = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 4, 7, Direction.HORIZONTAL)
    wp_sorry_57h = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 5, 7, Direction.HORIZONTAL)
    wp_sorry_67h = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 6, 7, Direction.HORIZONTAL)
    wp_sorry_77h = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter("R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 7, Direction.HORIZONTAL)

    wp_or_76v = WordPlacement([Letter("O", 1), Letter("R", 1)], [0, 1], 7, 6, Direction.VERTICAL)
    wp_or_77v = WordPlacement([Letter("O", 1), Letter("R", 1)], [0, 1], 7, 7, Direction.VERTICAL)
    wp_or_67h = WordPlacement([Letter("O", 1), Letter("R", 1)], [0, 1], 6, 7, Direction.HORIZONTAL)
    wp_or_77h = WordPlacement([Letter("O", 1), Letter("R", 1)], [0, 1], 7, 7, Direction.HORIZONTAL)

    find_words = search_word.find_possible_words(rack, board)
    assert find_words == {wp_sorry_73v,
                          wp_sorry_74v,
                          wp_sorry_75v,
                          wp_sorry_76v,
                          wp_sorry_77v,
                          ################
                          wp_sorry_37h,
                          wp_sorry_47h,
                          wp_sorry_57h,
                          wp_sorry_67h,
                          wp_sorry_77h,
                          ################
                          wp_or_76v,
                          wp_or_77v,
                          wp_or_67h,
                          wp_or_77h}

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
    board.get_tile(9, 7).set_letter(Letter("X", 30))
    board.get_tile(9, 8).set_letter(Letter("I", 1))

    dictionary = {"HELLO": True, "WORLD": True, "HELLS": True, "ROCKETCHAT": True, "LOITER": True, "RACKHELL": True,
                  "SHELL": True, "EL": True, "LE": True, "LEI": True, "LAXI": True}
    dictionary_perf = Dictionary(lang="fr")
    search_word = SearchWord(dictionary)

    rack = Rack([Letter("?", 1, True),
                 Letter("R", 1),
                 Letter("C", 1),
                 Letter("K", 10),
                 Letter("E", 1),
                 Letter("T", 1),
                 Letter("I", 1), ])

    wp_hello_75v = WordPlacement([Letter("H", 1), Letter("E", 1), Letter("L", 1), Letter("L", 1), Letter("O", 0, True)], [4], 7, 5, Direction.VERTICAL)
    wp_hells_75v = WordPlacement([Letter("H", 1), Letter("E", 1), Letter("L", 1), Letter("L", 1), Letter("S", 0, True)], [0], 7, 5, Direction.VERTICAL)
    wp_rocketchat_05h = WordPlacement([Letter("R", 1), Letter("O", 0, True), Letter("C", 1), Letter("K", 10), Letter("E", 1), Letter("T", 1), Letter("C", 1), Letter("H", 1), Letter("A", 1), Letter("T", 1)], [0, 1, 2, 3, 4, 5], 0, 5, Direction.HORIZONTAL)
    wp_loiter_78h = WordPlacement([Letter("L", 1), Letter("O", 0, True), Letter("I", 1), Letter("T", 1), Letter("E", 1), Letter("R", 1)], [1, 3, 4, 5], 7, 8, Direction.HORIZONTAL)
    wp_rackhell_71v = WordPlacement([Letter("R", 1), Letter("A", 0, True), Letter("C", 1), Letter("K", 10), Letter("H", 1), Letter("E", 1), Letter("L", 1), Letter("L", 1)], [0, 1, 2, 3], 7, 1, Direction.VERTICAL)
    wp_shell_74v = WordPlacement([Letter("S", 0, True), Letter("H", 1), Letter("E", 1), Letter("L", 1), Letter("L", 1)], [0], 7, 4, Direction.VERTICAL)
    wp_el_76h = WordPlacement([Letter("E", 1), Letter("L", 0, True)], [1], 7, 6, Direction.HORIZONTAL)
    wp_el_68h = WordPlacement([Letter("E", 1), Letter("L", 1)], [0], 6, 8, Direction.HORIZONTAL)
    wp_el_67h = WordPlacement([Letter("E", 1), Letter("L", 1)], [0], 6, 7, Direction.HORIZONTAL)
    wp_le_66h = WordPlacement([Letter("L", 0, True), Letter("E", 1)], [0], 6, 6, Direction.HORIZONTAL)
    wp_le_77h = WordPlacement([Letter("L", 1), Letter("E", 1)], [1], 7, 7, Direction.HORIZONTAL)
    wp_le_78h = WordPlacement([Letter("L", 1), Letter("E", 1)], [1], 7, 8, Direction.HORIZONTAL)
    wp_laxi_77h = WordPlacement([Letter("L", 1), Letter("A", 0, True), Letter("X", 30), Letter("I", 1)], [1, 3], 7, 7, Direction.HORIZONTAL)
    wp_lei_78h = WordPlacement([Letter("L", 1), Letter("E", 1), Letter("I", 1)], [1], 7, 8, Direction.HORIZONTAL)
    wp_lei_66h = WordPlacement([Letter("L", 0, True), Letter("E", 1), Letter("I", 1)], [0, 2], 6, 6, Direction.HORIZONTAL)

    find_words = search_word.find_possible_words(rack, board)
    assert find_words == {wp_hello_75v,
                          wp_hells_75v,
                          wp_rocketchat_05h,
                          wp_loiter_78h,
                          wp_rackhell_71v,
                          wp_shell_74v,
                          wp_el_76h,
                          wp_el_68h,
                          wp_el_67h,
                          wp_le_66h,
                          wp_le_77h,
                          wp_le_78h,
                          wp_lei_78h,
                          wp_laxi_77h,
                          wp_lei_66h}