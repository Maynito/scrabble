from abc import ABC

from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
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


def test_init_game():
    start_game = StartGame(nb_players=3, player_names=[
                           "Alice", "Bob", "Charlie"], game_language="en")

    game_mode = ClassicGameMode()

    game = game_mode.init_game(start_game)

    # test bag

    data = [
        ('?', 2, 0),
        ('E', 12, 1),
        ('A', 9, 1),
        ('I', 9, 1),
        ('O', 8, 1),
        ('R', 6, 1),
        ('N', 6, 1),
        ('T', 6, 1),
        ('L', 4, 1),
        ('S', 4, 1),
        ('U', 4, 1),
        ('D', 4, 2),
        ('G', 3, 2),
        ('B', 2, 3),
        ('C', 2, 3),
        ('M', 2, 3),
        ('P', 2, 3),
        ('F', 2, 4),
        ('H', 2, 4),
        ('V', 2, 4),
        ('W', 2, 4),
        ('Y', 2, 4),
        ('K', 1, 5),
        ('J', 1, 8),
        ('X', 1, 8),
        ('Q', 1, 10),
        ('Z', 1, 10)
    ]

    bag = game.get_bag()
    letters = bag.get_letters()
    letters += game.get_players()[0].get_rack().get_letters()
    letters += game.get_players()[1].get_rack().get_letters()
    letters += game.get_players()[2].get_rack().get_letters()

    assert len(letters) == 100
    for letter_str, count, value in data:
        letter = Letter(letter_str, value, letter_str == "?")
        assert letters.count(letter) == count

    for i in range(len(game.get_players())):
        assert game.get_players()[i].get_name() == "Player_" + str(i) if start_game.get_player_names() == [] else \
            start_game.get_player_names()[i]
        assert game.get_players()[i].get_score() == 0
        assert game.get_players()[i].get_id() == i
        assert len(game.get_players()[i].get_rack().get_letters()) == 7

    assert game.get_dictionary() == Dictionary(lang="en")

    board = game.get_board()
    assert board.get_height() == 15
    assert board.get_width() == 15

    board_str = [
        ['3W', '--', '--', '2L', '--', '--', '--', '3W',
            '--', '--', '--', '2L', '--', '--', '3W'],
        ['--', '2W', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '2W', '--'],
        ['--', '--', '2W', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2W', '--', '--'],
        ['2L', '--', '--', '2W', '--', '--', '--', '2L',
            '--', '--', '--', '2W', '--', '--', '2L'],
        ['--', '--', '--', '--', '2W', '--', '--', '--',
            '--', '--', '2W', '--', '--', '--', '--'],
        ['--', '3L', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '3L', '--'],
        ['--', '--', '2L', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2L', '--', '--'],
        ['3W', '--', '--', '2L', '--', '--', '--', '2W',
            '--', '--', '--', '2L', '--', '--', '3W'],
        ['--', '--', '2L', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2L', '--', '--'],
        ['--', '3L', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '3L', '--'],
        ['--', '--', '--', '--', '2W', '--', '--', '--',
            '--', '--', '2W', '--', '--', '--', '--'],
        ['2L', '--', '--', '2W', '--', '--', '--', '2L',
            '--', '--', '--', '2W', '--', '--', '2L'],
        ['--', '--', '2W', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2W', '--', '--'],
        ['--', '2W', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '2W', '--'],
        ['3W', '--', '--', '2L', '--', '--', '--', '3W',
            '--', '--', '--', '2L', '--', '--', '3W'],
    ]

    def _get_tile_from_board_str(i, j) -> Tile:
        if board_str[i][j] == '--':
            return Tile()
        else:
            str = board_str[i][j]

            coef = str[:-1]  # remove the last character (L or W)
            # convert the string to int
            coef = int(coef)

            if str[-1] == 'L':
                return Tile(letter_multiplier=coef)
            elif str[-1] == 'W':
                return Tile(word_multiplier=coef)
            else:
                assert False, "scrabble pattern infinite extended error"

    for i in range(15):
        for j in range(15):
            assert board.get_tile(i, j) == _get_tile_from_board_str(i, j)

    history = game.get_history()
    assert history.isEmptyUndo() == True
    assert history.isEmptyRedo() == True

    start_game_blitz = StartGame(game_language="en", nb_players=3, player_names=[
                                 "Alice", "Bob", "Charlie"], blitz=True, blitz_time=[10000, 1000, 10])
    game_mode_blitz = ClassicGameMode()
    game_blitz = game_mode_blitz.init_game(start_game_blitz)

    assert game_blitz.is_blitz() == True

    for player in game_blitz.get_players():
        assert game_blitz.get_clock().get_timer(player).get_remaining_time(
        ) == start_game_blitz.get_blitz_time()[player.get_id()] * 1000

    # test french

    start_game = StartGame(nb_players=3, player_names=[
                           "Alice", "Bob", "Charlie"], game_language="fr")
    game_mode = ClassicGameMode()
    game = game_mode.init_game(start_game)

    # test bag

    data = [
        ('?', 2, 0),
        ('E', 15, 1),
        ('A', 9, 1),
        ('I', 8, 1),
        ('N', 6, 1),
        ('O', 6, 1),
        ('R', 6, 1),
        ('S', 6, 1),
        ('T', 6, 1),
        ('U', 6, 1),
        ('L', 5, 1),
        ('D', 3, 2),
        ('G', 2, 2),
        ('M', 3, 2),
        ('B', 2, 3),
        ('C', 2, 3),
        ('P', 2, 3),
        ('F', 2, 4),
        ('H', 2, 4),
        ('V', 2, 4),
        ('J', 1, 8),
        ('Q', 1, 8),
        ('K', 1, 10),
        ('W', 1, 10),
        ('X', 1, 10),
        ('Y', 1, 10),
        ('Z', 1, 10)
    ]

    bag = game.get_bag()
    letters = bag.get_letters()
    letters += game.get_players()[0].get_rack().get_letters()
    letters += game.get_players()[1].get_rack().get_letters()
    letters += game.get_players()[2].get_rack().get_letters()

    assert len(letters) == 102
    for letter_str, count, value in data:
        letter = Letter(letter_str, value, letter_str == "?")
        assert letters.count(letter) == count


def test_end_game():
    game_mode = ClassicGameMode()

    # FINAL_PLAY

    players = [Player(0, "player1", Rack([Letter(letter="a", value=1)]), 100),
               Player(1, "player2", Rack([Letter(letter="a", value=10)]), 150),
               Player(2, "player3", Rack([Letter(letter="a", value=10)]), 150),
               Player(3, "player4", Rack([]), 100)]

    game = Game(Board(15, 15), players,
                BagOfLetters([]), Dictionary(lang="en"))
    game.set_current_player(players[3])
    game_mode._apply_surrender(game)
    game.set_current_player(players[0])

    game_mode.end_game(game, EndType.FINAL_PLAY)

    assert players[1].get_score() == 150 - \
        players[1].get_rack().get_letters()[0].get_value()
    assert players[0].get_score() == 100 - players[0].get_rack().get_letters()[0].get_value() + \
        players[1].get_rack().get_letters()[0].get_value() + \
        players[2].get_rack().get_letters()[0].get_value()
    assert players[2].get_score() == 150 - \
        players[2].get_rack().get_letters()[0].get_value()

    assert players[0].get_rank() == 2
    assert players[1].get_rank() == 1
    assert players[2].get_rank() == 1
    assert players[3].get_rank() == 4

    # BLOCKING

    players = [Player(0, "player1", Rack([Letter(letter="a", value=1)]), 100),
               Player(1, "player2", Rack([Letter(letter="a", value=10)]), 150),
               Player(2, "player3", Rack([Letter(letter="a", value=10)]), 150),
               Player(3, "player4", Rack([]), 100)]

    game = Game(Board(15, 15), players,
                BagOfLetters([]), Dictionary(lang="en"))
    game.set_current_player(players[3])
    game_mode._apply_surrender(game)
    game.set_current_player(players[0])
    game_mode.end_game(game, EndType.BLOCKING)

    assert players[1].get_score() == 150 - \
        players[1].get_rack().get_letters()[0].get_value()
    assert players[0].get_score() == 100 - \
        players[0].get_rack().get_letters()[0].get_value()
    assert players[2].get_score() == 150 - \
        players[2].get_rack().get_letters()[0].get_value()

    assert players[0].get_rank() == 2
    assert players[1].get_rank() == 1
    assert players[2].get_rank() == 1
    assert players[3].get_rank() == 4

    # REFUSAL_TO_PLAY

    players = [Player(0, "player1", Rack([Letter(letter="a", value=1)]), 100),
               Player(1, "player2", Rack([Letter(letter="a", value=10)]), 150),
               Player(2, "player3", Rack([Letter(letter="a", value=10)]), 150),
               Player(3, "player4", Rack([]), 100)]

    game = Game(Board(15, 15), players,
                BagOfLetters([]), Dictionary(lang="en"))
    game.set_current_player(players[3])
    game_mode._apply_surrender(game)
    game.set_current_player(players[0])
    game_mode.end_game(game, EndType.REFUSAL_TO_PLAY)

    assert players[1].get_score() == 150 - \
        players[1].get_rack().get_letters()[0].get_value()
    assert players[0].get_score() == 100 - \
        players[0].get_rack().get_letters()[0].get_value()
    assert players[2].get_score() == 150 - \
        players[2].get_rack().get_letters()[0].get_value()

    assert players[0].get_rank() == 2
    assert players[1].get_rank() == 1
    assert players[2].get_rank() == 1
    assert players[3].get_rank() == 4

    # NOT_ENDED

    players = [Player(0, "player1", Rack([Letter(letter="a", value=1)]), 100),
               Player(1, "player2", Rack([Letter(letter="a", value=10)]), 150),
               Player(2, "player3", Rack([Letter(letter="a", value=10)]), 150),
               Player(3, "player4", Rack([]), 100)]

    game = Game(Board(15, 15), players,
                BagOfLetters([]), Dictionary(lang="en"))
    game.set_current_player(players[3])
    game_mode._apply_surrender(game)
    game.set_current_player(players[0])
    game_mode.end_game(game, EndType.NOT_ENDED)

    assert players[0].get_score() == 100
    assert players[1].get_score() == 150
    assert players[2].get_score() == 150

    assert players[0].get_rank() == -1
    assert players[1].get_rank() == -1
    assert players[2].get_rank() == -1
    assert players[3].get_rank() == 4

    # NO_MORE_TIME

    players = [Player(0, "player1", Rack([Letter(letter="a", value=1)]), 100),
               Player(1, "player2", Rack([Letter(letter="a", value=10)]), 150),
               Player(2, "player3", Rack([Letter(letter="a", value=10)]), 150),
               Player(3, "player4", Rack([]), 100)]

    game = Game(Board(15, 15), players,
                BagOfLetters([]), Dictionary(lang="en"))
    game.set_current_player(players[3])
    game_mode._apply_surrender(game)
    game.set_current_player(players[0])
    game_mode.end_game(game, EndType.NO_MORE_TIME)

    assert players[0].get_score() == 99
    assert players[1].get_score() == 140
    assert players[2].get_score() == 140
    assert players[3].get_score() == 100

    assert players[0].get_rank() == 2
    assert players[1].get_rank() == 1
    assert players[2].get_rank() == 1
    assert players[3].get_rank() == 4


def test_is_action_valid():
    # Test word placement
    _test_is_word_placement_valid()
    # Test Trade letters
    _test_is_trade_letter_valid()
    # Test pass
    _test_is_pass_valid()
    # Test surrender
    _test_is_surrender_valid()


def _test_is_surrender_valid():
    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3)

    game = game_mode.init_game(start_game)

    action = Action(ActionType.SURRENDER)
    assert game_mode.is_action_valid(action, game) == True


def _test_is_pass_valid():
    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3)

    game = game_mode.init_game(start_game)

    action = Action(ActionType.PASS)
    assert game_mode.is_action_valid(action, game) == True


def _test_is_trade_letter_valid():
    # Check normal exchange
    # len(bag) >=7
    # the current player has the letters to exchange

    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3)

    game = game_mode.init_game(start_game)

    game.get_current_player().get_rack().add(Letter("a", 1))
    game.get_current_player().get_rack().add(Letter("b", 1))

    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("a", 1), Letter("b", 1)]))
    assert game_mode.is_action_valid(action, game) == True

    # other order
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("b", 1), Letter("a", 1)]))
    assert game_mode.is_action_valid(action, game) == True

    # Check current player has not the letters to exchange
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("z", 1), Letter("b", 1)]))
    ret = game_mode.is_action_valid(action, game)
    assert isinstance(ret, ControllerException) and ret.get_exception_code(
    ) == ExceptionCode.LETTER_NOT_IN_RACK and ret.get_data() == [Letter("z", 1)]

    # Check len(bag) < 7
    game.get_bag().draw(len(game.get_bag()) - 4)
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("a", 1), Letter("b", 1)]))
    ret = game_mode.is_action_valid(action, game)
    assert isinstance(ret, ControllerException) and ret.get_exception_code(
    ) == ExceptionCode.BAG_TOO_SMALL


def _test_is_word_placement_valid():
    """
                        -----+10-----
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

    player = Player(0, "player", Rack(
        [Letter('s', 1), Letter('a', 1), Letter('u', 1), Letter('s', 1), Letter('a', 1), Letter('g', 1),
         Letter('e', 1), Letter('S', 1), Letter('A', 1), Letter(
             'U', 1), Letter('S', 1), Letter('A', 1), Letter('G', 1),
         Letter('E', 1), Letter('S', 1), Letter('a', 1), Letter(
             'U', 1), Letter('s', 1), Letter('A', 1),
         Letter('g', 1), Letter('E', 1)]), 0)
    player2 = Player(1, "player2", Rack([]), 0)
    bag = BagOfLetters([])
    dictionary = Dictionary()

    game = Game(board, [player, player2], bag, dictionary)

    gamemode = ClassicGameMode()

    word_sausage_valid = [Letter('s', 1), Letter('a', 1), Letter('u', 1), Letter('s', 1), Letter('a', 1),
                          Letter('g', 1),
                          Letter('e', 1)]
    word_sausage_letter_index = [0, 1, 2, 3, 4, 5, 6]

    # word start at 7 7
    action_placement = WordPlacement(
        word_sausage_valid, word_sausage_letter_index, 7, 7, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert gamemode.is_action_valid(action, game) == True

    # words passes through 7 7
    action_placement = WordPlacement(
        word_sausage_valid, word_sausage_letter_index, 7, 5, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert gamemode.is_action_valid(action, game) == True

    action_placement = WordPlacement(
        word_sausage_valid, word_sausage_letter_index, 5, 7, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert gamemode.is_action_valid(action, game) == True

    # words not passes through 7 7
    action_placement = WordPlacement(
        word_sausage_valid, word_sausage_letter_index, 7, 5, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    action_placement = WordPlacement(
        word_sausage_valid, word_sausage_letter_index, 5, 7, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    action_placement = WordPlacement(
        word_sausage_valid, word_sausage_letter_index, 5, 5, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    # Min Maj is same
    word_sausage_maj = [Letter('S', 1), Letter('A', 1), Letter('U', 1), Letter('S', 1), Letter('A', 1), Letter('G', 1),
                        Letter('E', 1)]

    action_placement = WordPlacement(
        word_sausage_maj, word_sausage_letter_index, 7, 7, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert gamemode.is_action_valid(action, game) == True

    word_sausage_minmaj = [Letter('S', 1), Letter('a', 1), Letter('U', 1), Letter('s', 1), Letter('A', 1),
                           Letter('g', 1), Letter('E', 1)]

    action_placement = WordPlacement(
        word_sausage_minmaj, word_sausage_letter_index, 7, 7, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert gamemode.is_action_valid(action, game) == True

    board.fill_tile(7, 7, Letter('s', 1))
    board.fill_tile(8, 7, Letter('a', 1))
    board.fill_tile(9, 7, Letter('u', 1))
    board.fill_tile(10, 7, Letter('s', 1))
    board.fill_tile(11, 7, Letter('a', 1))
    board.fill_tile(12, 7, Letter('g', 1))
    board.fill_tile(13, 7, Letter('e', 1))

    player.get_rack().add(Letter('o', 1))
    player.get_rack().add(Letter('n', 1))
    player.get_rack().add(Letter('i', 1))
    player.get_rack().add(Letter('o', 1))
    player.get_rack().add(Letter('n', 1))
    player.get_rack().add(Letter('s', 1))

    # Link by add letter
    word_onions = [Letter('o', 1), Letter('n', 1), Letter('i', 1), Letter('o', 1), Letter('n', 1),
                   Letter('s', 1)]

    word_onions_letter_index = [0, 1, 2, 3, 4, 5]

    action_placement = WordPlacement(
        word_onions, word_onions_letter_index, 14, 2, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert gamemode.is_action_valid(action, game) == True

    board.fill_tile(14, 2, Letter('o', 1))
    board.fill_tile(14, 3, Letter('n', 1))
    board.fill_tile(14, 4, Letter('i', 1))
    board.fill_tile(14, 5, Letter('o', 1))
    board.fill_tile(14, 6, Letter('n', 1))
    board.fill_tile(14, 7, Letter('s', 1))

    # Not link
    word_aa = [Letter('A', 1), Letter('A', 1)]

    word_aa_letter_index = [0, 1]

    action_placement = WordPlacement(
        word_aa, word_aa_letter_index, 0, 0, Direction.HORIZONTAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    # Bad positions
    action_placement = WordPlacement(
        word_onions, word_aa_letter_index, 35, 15, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    action_placement = WordPlacement(
        word_onions, word_aa_letter_index, 14, 35, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    # Not have Letter
    word_zoos = [Letter('z', 1), Letter('o', 1), Letter('o', 1)]

    word_zoos_letter_index = [0, 1, 2]

    action_placement = WordPlacement(
        word_zoos, word_zoos_letter_index, 7, 4, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    # Not in dico
    word_min_not_dico = [Letter('d', 1), Letter('s', 1), Letter(
        'f', 1), Letter('s', 1), Letter('q', 1), Letter('f', 1)]

    word_min_not_dico_letter_index = [0, 1, 2, 3, 4, 5]

    action_placement = WordPlacement(
        word_min_not_dico, word_min_not_dico_letter_index, 2, 13, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    word_maj_not_dico = [Letter('A', 1), Letter('D', 1), Letter(
        'F', 1), Letter('G', 1), Letter('H', 1), Letter('C', 1)]

    action_placement = WordPlacement(
        word_maj_not_dico, word_min_not_dico_letter_index, 2, 13, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, action_placement)
    assert isinstance(gamemode.is_action_valid(
        action, game), ControllerException)

    # TODO : add test with blank letter


def test_is_game_over():
    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3)

    game = game_mode.init_game(start_game)

    assert game_mode.is_game_over(game) == EndType.NOT_ENDED

    players = game.get_players()

    #### Test surrender ####
    players[1].set_surrendered(True)
    assert game_mode.is_game_over(game) == EndType.NOT_ENDED

    players[2].set_surrendered(True)
    assert game_mode.is_game_over(game) == EndType.FORFEIT

    #### test final play ####

    game = Game(
        Board(1, 1),
        [Player(0, "player1", Rack([Letter(letter="a", value=1)])),
         Player(1, "player2", Rack([]))],
        BagOfLetters([Letter(letter="a", value=1)]),
        Dictionary(lang="en")
    )

    assert game_mode.is_game_over(game) == EndType.NOT_ENDED

    game.get_bag().draw(1)
    letter = Letter(letter="a", value=1)
    game.get_players()[1].get_rack().add(letter)

    assert game_mode.is_game_over(game) == EndType.NOT_ENDED

    game.get_players()[1].get_rack().remove(letter)

    assert game_mode.is_game_over(game) == EndType.FINAL_PLAY

    #### test refusal to play ####

    bag = BagOfLetters([])

    for i in range(7):
        bag.add(Letter(letter="a", value=1))

    game = Game(
        Board(1, 1),
        [Player(0, "player1", Rack([Letter(letter="a", value=1)])), Player(1, "player2", Rack([])),
         Player(2, "player3", Rack([]))],
        bag,
        Dictionary(lang="en")
    )

    assert game_mode.is_game_over(game) == EndType.NOT_ENDED

    players = game.get_players()

    for player in players:
        player.set_nb_skips(2)

    assert game_mode.is_game_over(game) == EndType.NOT_ENDED

    players[0].set_nb_skips(3)
    assert game_mode.is_game_over(game) == EndType.NOT_ENDED
    players[1].set_nb_skips(3)
    assert game_mode.is_game_over(game) == EndType.NOT_ENDED
    players[2].set_nb_skips(3)
    assert game_mode.is_game_over(game) == EndType.REFUSAL_TO_PLAY

    #### test blocking ####
    game.get_bag().draw(1)  # 6 letters left

    assert game_mode.is_game_over(game) == EndType.BLOCKING
    players[0].set_nb_skips(0)
    assert game_mode.is_game_over(game) == EndType.NOT_ENDED
    players[0].add_nb_skips()
    assert game_mode.is_game_over(game) == EndType.BLOCKING
    for player in players:
        player.set_nb_skips(1)
    assert game_mode.is_game_over(game) == EndType.BLOCKING


def test_apply_action():
    _test_apply_word_placement()

    # not implement yet in GameMode.py
    _test_apply_trade_letters()

    _test_apply_pass()

    _test_apply_surrender()


def _test_apply_surrender():
    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3)

    game = game_mode.init_game(start_game)

    for player in game.get_players():
        assert player.is_surrendered() == False

    action = Action(ActionType.SURRENDER)
    game_mode.apply_action(action, game)

    for player in game.get_players():
        if player == game.get_current_player():
            assert player.is_surrendered() == True
            assert player.get_rank() == len(game.get_players())
        else:
            assert player.is_surrendered() == False


def _test_apply_pass():
    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3)

    game = game_mode.init_game(start_game)

    for player in game.get_players():
        assert player.get_nb_skips() == 0

    action = Action(ActionType.PASS)
    game_mode.apply_action(action, game)

    for player in game.get_players():
        if player == game.get_current_player():
            assert player.get_nb_skips() == 1
        else:
            assert player.get_nb_skips() == 0

    action = Action(ActionType.PASS)
    game_mode.apply_action(action, game)

    for player in game.get_players():
        if player == game.get_current_player():
            assert player.get_nb_skips() == 2
        else:
            assert player.get_nb_skips() == 0

    action = Action(ActionType.PASS)
    game_mode.apply_action(action, game)

    for player in game.get_players():
        if player == game.get_current_player():
            assert player.get_nb_skips() == 3
        else:
            assert player.get_nb_skips() == 0


def _test_apply_trade_letters():
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("A", 1), Letter("B", 1)]))
    game = Game(Board(15, 15), [Player(0, "player1", Rack([Letter("A", 1), Letter("B", 1)]), 0)],
                BagOfLetters([Letter("C", 1), Letter("D", 1)]), Dictionary(lang="en"))

    assert Letter("A", 1) in game.get_current_player().get_rack().get_letters()
    assert Letter("B", 1) in game.get_current_player().get_rack().get_letters()

    assert Letter("C", 1) in game.get_bag().get_letters()
    assert Letter("D", 1) in game.get_bag().get_letters()

    assert len(game.get_bag().get_letters()) == 2
    assert len(game.get_current_player().get_rack().get_letters()) == 2

    game_mode = ClassicGameMode()
    game_mode.apply_action(action, game)

    assert Letter("A", 1) in game.get_bag().get_letters()
    assert Letter("B", 1) in game.get_bag().get_letters()

    assert Letter("C", 1) in game.get_current_player().get_rack().get_letters()
    assert Letter("D", 1) in game.get_current_player().get_rack().get_letters()

    assert len(game.get_bag().get_letters()) == 2
    assert len(game.get_current_player().get_rack().get_letters()) == 2

    # Player trade two same letters but has only one copy
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("C", 1), Letter("C", 1)]))
    assert isinstance(game_mode.is_action_valid(
        action, game), ControllerException)

    # Player trade two letters but has only one of them
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("A", 1), Letter("B", 1)]))
    assert isinstance(game_mode.is_action_valid(
        action, game), ControllerException)

    # Player trade three letters but has only two
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("C", 1), Letter("D", 1), Letter("E", 1)]))
    assert isinstance(game_mode.is_action_valid(
        action, game), ControllerException)

    game = Game(Board(15, 15), [Player(0, "player1", Rack([Letter("A", 1), Letter("B", 1)]), 0)],
                BagOfLetters([]), Dictionary(lang="en"))

    # Player trade letters but bag is empty
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("A", 1), Letter("B", 1)]))
    assert isinstance(game_mode.is_action_valid(
        action, game), ControllerException)

    game = Game(Board(15, 15), [Player(0, "player1", Rack([Letter("A", 1), Letter("A", 1)]), 0)],
                BagOfLetters([Letter("B", 1), Letter("B", 1)]), Dictionary(lang="en"))

    # Player trade two same letters
    action = Action(ActionType.TRADE_LETTERS, TradeLetters(
        [Letter("A", 1), Letter("A", 1)]))
    game_mode.apply_action(action, game)

    assert Letter("A", 1) not in game.get_current_player(
    ).get_rack().get_letters()
    assert Letter("B", 1) not in game.get_bag().get_letters()


def _test_apply_word_placement():
    """
                            -----+10-----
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
        j |_|_|_|_|_|_|_|_|S|M|A|R|T|_|_|
        k |_|_|_|_|_|_|_|_|_|_|_|_|E|_|_|
        l |_|_|_|_|_|_|_|_|_|C|A|T|S|_|_|
        m |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
        n |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
        o |_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|

        >> h8h SAUSAGE
        >> c15v ONIONS
        >> d11h ARGON
        >> f12h TRIO
        >> cheat j9h SMART
        >> cheat l10h CAT
        >> c13v AGGREGATES ## testing scrabble + 50 points
        """
    board = Board(15, 15)

    for i in range(15):
        for j in range(15):
            if i == 9 and j == 12:  # T of AGGREGATES, must be taken into account
                board.set_tile(j, i, Tile(
                    word_multiplier=7, letter_multiplier=3))
            elif i == 4 and j == 12:  # G 2nd of AGGREGATES, must be taken into account
                board.set_tile(j, i, Tile(letter_multiplier=-5))
            elif i == 11 and j == 12:  # S of AGGREGATES, must be taken into account
                board.set_tile(j, i, Tile(word_multiplier=-2))
            elif i == 3 and j == 12:  # G 1st of AGGREGATES, should not be taken into account
                board.set_tile(j, i, Tile(letter_multiplier=3))
            elif i == 5 and j == 12:  # R 1st of AGGREGATES, should not be taken into account
                board.set_tile(j, i, Tile(word_multiplier=-4))
            elif i == 3 and j == 14:  # N of ARGON, should not be taken into account
                board.set_tile(j, i, Tile(letter_multiplier=2))
            elif i == 7 and j == 9:  # U of SAUSAGES, should not be taken into account
                board.set_tile(j, i, Tile(letter_multiplier=-15))
            elif i == 11 and j == 10:  # A of CAT, should not be taken into account
                board.set_tile(j, i, Tile(
                    word_multiplier=2, letter_multiplier=4))
            else:
                board.set_tile(j, i, Tile())

    rack1 = Rack([Letter('A', 1),
                  Letter('G', 2),
                  Letter('E', 1),
                  Letter("A", 1),
                  Letter("T", 1),
                  Letter("E", 1),
                  Letter("S", -11)])

    player = Player(0, "player", rack1, 0)
    player2 = Player(1, "player2", Rack([]), 0)
    bag = BagOfLetters([Letter('Z', 1) if i %
                       2 else Letter('W', 2) for i in range(10)])
    dictionary = Dictionary()

    game_mode = ClassicGameMode()

    game = Game(board, [player, player2], bag, dictionary)

    board.fill_tile(7, 7, Letter('s', 1))
    board.fill_tile(8, 7, Letter('a', -3))
    board.fill_tile(9, 7, Letter('u', 1))
    board.fill_tile(10, 7, Letter('s', 1))
    board.fill_tile(11, 7, Letter('a', 1))
    board.fill_tile(12, 7, Letter('g', 1))
    board.fill_tile(13, 7, Letter('e', 1))

    board.fill_tile(14, 2, Letter('o', 1))
    board.fill_tile(14, 3, Letter('n', 1))
    board.fill_tile(14, 4, Letter('i', 1))
    board.fill_tile(14, 5, Letter('o', 1))
    board.fill_tile(14, 6, Letter('n', 1))
    board.fill_tile(14, 7, Letter('s', 1))

    board.fill_tile(10, 3, Letter('a', 1))
    board.fill_tile(11, 3, Letter('r', 6))
    board.fill_tile(12, 3, Letter('g', 1))
    board.fill_tile(13, 3, Letter('o', 1))

    board.fill_tile(11, 5, Letter('t', 1))
    board.fill_tile(12, 5, Letter('r', 1))
    board.fill_tile(13, 5, Letter('i', 1))

    board.fill_tile(9, 11, Letter('c', 6))
    board.fill_tile(10, 11, Letter('a', -3))
    board.fill_tile(11, 11, Letter('t', 1))

    board.fill_tile(8, 9, Letter('s', 1))
    board.fill_tile(9, 9, Letter('m', 1))
    board.fill_tile(10, 9, Letter('a', 1))
    board.fill_tile(11, 9, Letter('r', 1))

    # Play c13v AGGREGATES

    word = [Letter('A', 1),
            board.get_tile(12, 3).get_letter(),
            Letter('G', 2),
            board.get_tile(12, 5).get_letter(),
            Letter('E', 1),
            board.get_tile(12, 7).get_letter(),
            Letter("A", 1),
            Letter("T", 1),
            Letter("E", 1),
            Letter("S", -11)]

    letter_index = [0, 2, 4, 6, 7, 8, 9]

    actionPlacement = WordPlacement(
        word, letter_index, 12, 2, Direction.VERTICAL)
    action = Action(ActionType.WORD_PLACEMENT, actionPlacement)
    assert game_mode.is_action_valid(action, game) == True
    game_mode.apply_action(action, game)

    # Check the word is well placed
    for i in range(len(word)):
        assert board.get_tile(12, 2 + i).get_letter() == word[i]

    # Check the score

    score = 50
    mult_aggregates = 7 * (-2)
    letters_aggregates = 1 * 1 + 1 + 2 * \
        (-5) + 1 + 1 * 1 + 1 + 1 * 1 + 1 * 3 + 1 * 1 + (-11) * 1
    score += (letters_aggregates * mult_aggregates)

    mult_cats = -2
    letters_cats = 6 + -3 + 1 + -11
    score += (letters_cats * mult_cats)

    mult_smart = 7
    letter_smart = 1 + 1 + 1 + 1 + 1 * 3
    score += (letter_smart * mult_smart)

    assert player.get_score() == score

    # Check the rack and the bag
    assert len(player.get_rack()) == 7
    assert len(game.get_bag()) == 3
    for letter in game.get_bag():
        assert letter == Letter('Z', 1) or letter == Letter('W', 2)
    for letter in game.get_current_player().get_rack():
        assert letter == Letter('Z', 1) or letter == Letter('W', 2)


def test_get_next_player():
    game_mode = ClassicGameMode()

    start_game = StartGame(nb_players=3, blitz=True,
                           blitz_time=[1000, 1000, 1000])

    game = game_mode.init_game(start_game)

    assert game_mode.get_next_player(game) == game.get_players()[1]

    game.set_current_player(game.get_players()[1])
    assert game_mode.get_next_player(game) == game.get_players()[2]

    game.set_current_player(game.get_players()[2])
    assert game_mode.get_next_player(game) == game.get_players()[0]

    # Test with a player that has surrendered
    game.set_current_player(game.get_players()[0])

    game.get_current_player().set_surrendered(True)
    assert game_mode.get_next_player(game) == game.get_players()[1]

    game.set_current_player(game.get_players()[1])
    assert game_mode.get_next_player(game) == game.get_players()[2]
    game.set_current_player(game.get_players()[2])
    assert game_mode.get_next_player(game) == game.get_players()[1]

    game.get_clock().get_timer(game.get_current_player()).reduce(
        999*1000)  # player 2 (-999 seconds)
    assert game_mode.get_next_player(game) == game.get_players()[1]
    game.set_current_player(game.get_players()[1])
    assert game_mode.get_next_player(game) == game.get_players()[2]

    game.set_current_player(game.get_players()[2])
    game.get_clock().get_timer(game.get_current_player()).reduce(
        1*1000)  # player 2 (lost by time) (-1 seconds => 0 seconds left)
    assert game_mode.get_next_player(game) == game.get_players()[1]
    game.set_current_player(game.get_players()[1])
    assert game_mode.get_next_player(game) == game.get_players()[
        1]  # player 2 lost by time

    # Test all players have surrendered
    game.get_current_player().set_surrendered(True)
    try:
        game_mode.get_next_player(game)
        assert False
    except AssertionError:
        pass
