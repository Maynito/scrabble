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
    start_game = StartGame(nb_players=3, player_names=["Alice", "Bob", "Charlie"], game_language="en", game_mode=GameModeType.SUPER)

    game_mode = SuperGameMode()

    game = game_mode.init_game(start_game)

    # todo: don't test private methods !
    assert len(game.get_bag().get_letters()) == (len(game_mode._get_letters_to_draw("en")) * 2) - len(game.get_players()) * 7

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
        ['4W','--','--','2L','--','--','--','3W','--','--','2L','--','--','3W','--','--','--','2L','--','--','4W'],
        ['--','2W','--','--','3L','--','--','--','2W','--','--','--','2W','--','--','--','3L','--','--','2W','--'],
        ['--','--','2W','--','--','4L','--','--','--','2W','--','2W','--','--','--','4L','--','--','2W','--','--'],
        ['2L','--','--','3W','--','--','2L','--','--','--','3W','--','--','--','2L','--','--','3W','--','--','2L'],
        ['--','3L','--','--','2W','--','--','--','3L','--','--','--','3L','--','--','--','2W','--','--','3L','--'],
        ['--','--','4L','--','--','2W','--','--','--','2L','--','2L','--','--','--','2W','--','--','4L','--','--'],
        ['--','--','--','2L','--','--','2W','--','--','--','2L','--','--','--','2W','--','--','2L','--','--','--'],
        ['3W','--','--','--','--','--','--','2W','--','--','--','--','--','2W','--','--','--','--','--','--','3W'],
        ['--','2W','--','--','3L','--','--','--','3L','--','--','--','3L','--','--','--','3L','--','--','2W','--'],
        ['--','--','2W','--','--','2L','--','--','--','2L','--','2L','--','--','--','2L','--','--','2W','--','--'],
        ['2L','--','--','3W','--','--','2L','--','--','--','2W','--','--','--','2L','--','--','3W','--','--','2L'],
        ['--','--','2W','--','--','2L','--','--','--','2L','--','2L','--','--','--','2L','--','--','2W','--','--'],
        ['--','2W','--','--','3L','--','--','--','3L','--','--','--','3L','--','--','--','3L','--','--','2W','--'],
        ['3W','--','--','--','--','--','--','2W','--','--','--','--','--','2W','--','--','--','--','--','--','3W'],
        ['--','--','--','2L','--','--','2W','--','--','--','2L','--','--','--','2W','--','--','2L','--','--','--'],
        ['--','--','4L','--','--','2W','--','--','--','2L','--','2L','--','--','--','2W','--','--','4L','--','--'],
        ['--','3L','--','--','2W','--','--','--','3L','--','--','--','3L','--','--','--','2W','--','--','3L','--'],
        ['2L','--','--','3W','--','--','2L','--','--','--','3W','--','--','--','2L','--','--','3W','--','--','2L'],
        ['--','--','2W','--','--','4L','--','--','--','2W','--','2W','--','--','--','4L','--','--','2W','--','--'],
        ['--','2W','--','--','3L','--','--','--','2W','--','--','--','2W','--','--','--','3L','--','--','2W','--'],
        ['4W','--','--','2L','--','--','--','3W','--','--','2L','--','--','3W','--','--','--','2L','--','--','4W'],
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

    start_game_blitz = StartGame(game_language="en", nb_players=3, player_names=["Alice", "Bob", "Charlie"], blitz=True, blitz_time=[10000, 1000, 10])
    game_mode_blitz = ClassicGameMode()
    game_blitz = game_mode_blitz.init_game(start_game_blitz)

    assert game_blitz.is_blitz() == True

    for player in game_blitz.get_players():
        assert game_blitz.get_clock().get_timer(player).get_remaining_time() == start_game_blitz.get_blitz_time()[player.get_id()] * 1000
