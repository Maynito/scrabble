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


from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.GameMode.GameModeType import GameModeType

from scrabble.Model.GameMode.SuperGameMode import SuperGameMode


def test_init_game():
    start_game = StartGame(nb_players=3, player_names=[
                           "Alice", "Bob", "Charlie"], game_language="en", game_mode=GameModeType.SUPER)

    game_mode = SuperGameMode()

    game = game_mode.init_game(start_game)

    # test bag

    data = [
        ('?', 4, 0),
        ('E', 24, 1),
        ('A', 16, 1),
        ('O', 15, 1),
        ('T', 15, 1),
        ('I', 13, 1),
        ('N', 13, 1),
        ('R', 13, 1),
        ('S', 10, 1),
        ('L', 7, 1),
        ('U', 7, 1),
        ('D', 8, 2),
        ('G', 5, 2),
        ('C', 6, 3),
        ('M', 6, 3),
        ('B', 4, 3),
        ('P', 4, 3),
        ('H', 5, 4),
        ('F', 4, 4),
        ('W', 4, 4),
        ('Y', 4, 4),
        ('V', 3, 4),
        ('K', 2, 5),
        ('J', 2, 8),
        ('X', 2, 8),
        ('Q', 2, 10),
        ('Z', 2, 10)
    ]

    bag = game.get_bag()
    letters = bag.get_letters()
    letters += game.get_players()[0].get_rack().get_letters()
    letters += game.get_players()[1].get_rack().get_letters()
    letters += game.get_players()[2].get_rack().get_letters()

    assert len(letters) == 200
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

    assert board.get_height() == 21
    assert board.get_width() == 21

    board_str = [
        ['4W', '--', '--', '2L', '--', '--', '--', '3W', '--', '--', '2L',
            '--', '--', '3W', '--', '--', '--', '2L', '--', '--', '4W'],
        ['--', '2W', '--', '--', '3L', '--', '--', '--', '2W', '--', '--',
            '--', '2W', '--', '--', '--', '3L', '--', '--', '2W', '--'],
        ['--', '--', '2W', '--', '--', '4L', '--', '--', '--', '2W', '--',
            '2W', '--', '--', '--', '4L', '--', '--', '2W', '--', '--'],
        ['2L', '--', '--', '3W', '--', '--', '2L', '--', '--', '--', '3W',
            '--', '--', '--', '2L', '--', '--', '3W', '--', '--', '2L'],
        ['--', '3L', '--', '--', '2W', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '2W', '--', '--', '3L', '--'],
        ['--', '--', '4L', '--', '--', '2W', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2W', '--', '--', '4L', '--', '--'],
        ['--', '--', '--', '2L', '--', '--', '2W', '--', '--', '--', '2L',
            '--', '--', '--', '2W', '--', '--', '2L', '--', '--', '--'],
        ['3W', '--', '--', '--', '--', '--', '--', '2W', '--', '--', '--',
            '--', '--', '2W', '--', '--', '--', '--', '--', '--', '3W'],
        ['--', '2W', '--', '--', '3L', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '3L', '--', '--', '2W', '--'],
        ['--', '--', '2W', '--', '--', '2L', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2L', '--', '--', '2W', '--', '--'],
        ['2L', '--', '--', '3W', '--', '--', '2L', '--', '--', '--', '2W',
            '--', '--', '--', '2L', '--', '--', '3W', '--', '--', '2L'],
        ['--', '--', '2W', '--', '--', '2L', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2L', '--', '--', '2W', '--', '--'],
        ['--', '2W', '--', '--', '3L', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '3L', '--', '--', '2W', '--'],
        ['3W', '--', '--', '--', '--', '--', '--', '2W', '--', '--', '--',
            '--', '--', '2W', '--', '--', '--', '--', '--', '--', '3W'],
        ['--', '--', '--', '2L', '--', '--', '2W', '--', '--', '--', '2L',
            '--', '--', '--', '2W', '--', '--', '2L', '--', '--', '--'],
        ['--', '--', '4L', '--', '--', '2W', '--', '--', '--', '2L', '--',
            '2L', '--', '--', '--', '2W', '--', '--', '4L', '--', '--'],
        ['--', '3L', '--', '--', '2W', '--', '--', '--', '3L', '--', '--',
            '--', '3L', '--', '--', '--', '2W', '--', '--', '3L', '--'],
        ['2L', '--', '--', '3W', '--', '--', '2L', '--', '--', '--', '3W',
            '--', '--', '--', '2L', '--', '--', '3W', '--', '--', '2L'],
        ['--', '--', '2W', '--', '--', '4L', '--', '--', '--', '2W', '--',
            '2W', '--', '--', '--', '4L', '--', '--', '2W', '--', '--'],
        ['--', '2W', '--', '--', '3L', '--', '--', '--', '2W', '--', '--',
            '--', '2W', '--', '--', '--', '3L', '--', '--', '2W', '--'],
        ['4W', '--', '--', '2L', '--', '--', '--', '3W', '--', '--', '2L',
            '--', '--', '3W', '--', '--', '--', '2L', '--', '--', '4W'],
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

    for i in range(21):
        for j in range(21):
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
                           "Alice", "Bob", "Charlie"], game_language="fr", game_mode=GameModeType.SUPER)
    game_mode = SuperGameMode()
    game = game_mode.init_game(start_game)

    # test bag

    data = [
        ('?', 4, 0),
        ('E', 30, 1),
        ('A', 18, 1),
        ('I', 16, 1),
        ('N', 12, 1),
        ('O', 12, 1),
        ('R', 12, 1),
        ('S', 12, 1),
        ('T', 12, 1),
        ('U', 12, 1),
        ('L', 10, 1),
        ('D', 6, 2),
        ('G', 4, 2),
        ('M', 6, 2),
        ('B', 4, 3),
        ('C', 4, 3),
        ('P', 4, 3),
        ('F', 4, 4),
        ('H', 4, 4),
        ('V', 4, 4),
        ('J', 2, 8),
        ('Q', 2, 8),
        ('K', 2, 10),
        ('W', 2, 10),
        ('X', 2, 10),
        ('Y', 2, 10),
        ('Z', 2, 10)
    ]

    bag = game.get_bag()
    letters = bag.get_letters()
    letters += game.get_players()[0].get_rack().get_letters()
    letters += game.get_players()[1].get_rack().get_letters()
    letters += game.get_players()[2].get_rack().get_letters()
    assert len(letters) == 204
    for letter_str, count, value in data:
        letter = Letter(letter_str, value, letter_str == "?")
        assert letters.count(letter) == count
