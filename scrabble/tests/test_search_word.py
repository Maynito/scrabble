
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

    wp_sorry_77h_r1 = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", blank=True), Letter(
        "R", 1), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 7, Direction.HORIZONTAL)
    wp_sorry_77h_r2 = WordPlacement([Letter("S", 1), Letter("O", 1), Letter("R", 1), Letter(
        "R", blank=True), Letter("Y", 20)], [0, 1, 2, 3, 4], 7, 7, Direction.HORIZONTAL)

    wp_or_77h = WordPlacement([Letter("O", 1), Letter("R", 1)], [
                              0, 1], 7, 7, Direction.HORIZONTAL)
    wp_or_77h_with_blank1 = WordPlacement([Letter("O", blank=True), Letter("R", 1)], [
                                          0, 1], 7, 7, Direction.HORIZONTAL)
    wp_or_77h_with_blank2 = WordPlacement([Letter("O", 1), Letter("R", blank=True)], [
                                          0, 1], 7, 7, Direction.HORIZONTAL)

    find_words = search_word.find_possible_words(rack, board)

    expected_set = set()
    expected_set.update({wp_sorry_77h_r1, wp_sorry_77h_r2,
                        wp_or_77h, wp_or_77h_with_blank1, wp_or_77h_with_blank2})

    assert find_words == expected_set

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

    search_word = SearchWord(dictionary)

    rack = Rack([Letter("?", 1, True),
                 Letter("R", 1),
                 Letter("C", 1),
                 Letter("K", 10),
                 Letter("E", 1),
                 Letter("T", 1),
                 Letter("I", 1)])

    wp_rackhell_71v = WordPlacement([Letter("R", 1, False), Letter("A", 1, True), Letter("C", 1, False), Letter("K", 10, False), Letter(
        "H", 1, False), Letter("E", 1, False), Letter("L", 1, False), Letter("L", 1, False)], [0, 1, 2, 3], 7, 1, Direction.VERTICAL)
    wp_rocketchat_05h = WordPlacement([Letter("R", 1, False), Letter("O", 1, True), Letter("C", 1, False), Letter("K", 10, False), Letter("E", 1, False), Letter(
        "T", 1, False), Letter("C", 1, False), Letter("H", 1, False), Letter("A", 1, False), Letter("T", 1, False)], [0, 1, 2, 3, 4, 5], 0, 5, Direction.HORIZONTAL)
    wp_el_68h = WordPlacement([Letter("E", 1, True), Letter("L", 1, False)], [
                              0], 6, 8, Direction.HORIZONTAL)
    wp_shell_74v = WordPlacement([Letter("S", 1, True), Letter("H", 1, False), Letter(
        "E", 1, False), Letter("L", 1, False), Letter("L", 1, False)], [0], 7, 4, Direction.VERTICAL)
    wp_le_66h = WordPlacement([Letter("L", 1, True), Letter("E", 1, False)], [
                              0], 6, 6, Direction.HORIZONTAL)
    wp_el_67h = WordPlacement([Letter("E", 1, False), Letter("L", 1, False)], [
                              0], 6, 7, Direction.HORIZONTAL)
    wp_hells_75v = WordPlacement([Letter("H", 1, False), Letter("E", 1, False), Letter(
        "L", 1, False), Letter("L", 1, False), Letter("S", 1, True)], [4], 7, 5, Direction.VERTICAL)
    wp_laxi_77h = WordPlacement([Letter("L", 1, False), Letter("A", 1, True), Letter(
        "X", 30, False), Letter("I", 1, False)], [1, 3], 7, 7, Direction.HORIZONTAL)
    wp_lei_78h = WordPlacement([Letter("L", 1, False), Letter(
        "E", 1, True), Letter("I", 1, False)], [1], 7, 8, Direction.HORIZONTAL)
    wp_el_68h_1 = WordPlacement([Letter("E", 1, False), Letter("L", 1, False)], [
                                0], 6, 8, Direction.HORIZONTAL)
    wp_loiter_78h = WordPlacement([Letter("L", 1, False), Letter("O", 1, True), Letter("I", 1, False), Letter(
        "T", 1, False), Letter("E", 1, False), Letter("R", 1, False)], [1, 3, 4, 5], 7, 8, Direction.HORIZONTAL)
    wp_lei_78h_1 = WordPlacement([Letter("L", 1, False), Letter(
        "E", 1, False), Letter("I", 1, False)], [1], 7, 8, Direction.HORIZONTAL)
    wp_el_67h_1 = WordPlacement([Letter("E", 1, True), Letter("L", 1, False)], [
                                0], 6, 7, Direction.HORIZONTAL)
    wp_hello_75v = WordPlacement([Letter("H", 1, False), Letter("E", 1, False), Letter(
        "L", 1, False), Letter("L", 1, False), Letter("O", 1, True)], [4], 7, 5, Direction.VERTICAL)

    find_words = search_word.find_possible_words(rack, board)

    for word_placement in find_words:
        print(word_placement)

    expected_set = set()
    expected_set.update({
        wp_rackhell_71v,
        wp_rocketchat_05h,
        wp_el_68h,
        wp_shell_74v,
        wp_le_66h,
        wp_el_67h,
        wp_hells_75v,
        wp_laxi_77h,
        wp_lei_78h,
        wp_el_68h_1,
        wp_loiter_78h,
        wp_lei_78h_1,
        wp_el_67h_1,
        wp_hello_75v
    })

    assert find_words == expected_set
