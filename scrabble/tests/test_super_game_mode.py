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
    for i in range(21):
        for j in range(21):
            tile = board.get_tile(i, j)
            # quadruple the value of the word
            if (i, j) in [(0, 0), (0, 20), (20, 0), (20, 20)]:
                assert tile.get_word_multiplier() == 4
            # triple the value of the word
            elif (i, j) in [(0, 7), (0, 13), (7, 0), (7, 20), (13, 0), (13, 20), (20, 7), (20, 13),
                            (3, 3), (10, 3), (17, 3), (3, 10), (3, 17), (10, 17), (17, 10), (17, 17)]:
                assert tile.get_word_multiplier() == 3
            # double the value of the word
            elif (i, j) in [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (7, 13),
                            (14, 14), (15, 15), (16, 16), (17, 17), (18, 18), (19, 19),
                            (1, 19), (2, 18), (3, 17), (4, 16), (5, 15), (6, 14), (13, 7), (13, 13),
                            (14, 6), (15, 5), (16, 4), (17, 3), (18, 2), (19, 1),
                            (1, 8), (2, 9), (11, 2), (12, 1), (8, 1), (9, 2), (2, 11), (1, 12),
                            (8, 19), (9, 18), (11, 18), (12, 19), (19, 8), (18, 9), (18, 11), (19, 12), (10,10)]:
                assert tile.get_word_multiplier() == 2
            # quadruple the value of the letter
            elif (i, j) in [(2, 5), (5, 2), (2, 15), (5, 18), (15, 2), (18, 5), (15, 18), (18, 15)]:
                assert tile.get_letter_multiplier() == 4
            # triple the value of the letter
            elif (i, j) in [(4, 1), (1, 4), (16, 1), (1, 16), (4, 19), (19, 4), (16, 19), (19, 16),
                            (4, 8), (8, 4), (16, 4), (4, 16), (8, 19), (19, 8), (16, 8), (8, 16),
                            (8, 8), (12, 8), (8, 12), (12, 12), (12, 4), (4, 12), (12, 16), (16, 12)]:
                assert tile.get_letter_multiplier() == 3
            # double the value of the letter
            elif (i, j) in [(0, 3), (3, 0), (0, 17), (17, 0), (3, 6), (6, 3), (10, 0), (0, 10), (14, 3), (3, 14),
                            (20, 3), (3, 20), (20, 17), (17, 20), (17, 6), (6, 17), (20, 10), (10, 20), (14, 17), (17, 14),
                            (10, 3), (3, 10), (14, 10), (10, 14), (9, 15), (11, 15), (15, 9), (15, 11),
                            (10, 6), (9, 5), (11, 5), (6, 10), (5, 9), (5, 11)]:
                assert tile.get_letter_multiplier() == 2
            # Default tiles: no multiplier
            else:
                assert tile.get_word_multiplier() == 1
                assert tile.get_letter_multiplier() == 1

    history = game.get_history()
    assert history.isEmptyUndo() == True
    assert history.isEmptyRedo() == True

    start_game_blitz = StartGame(game_language="en", nb_players=3, player_names=["Alice", "Bob", "Charlie"], blitz=True, blitz_time=[10000, 1000, 10])
    game_mode_blitz = ClassicGameMode()
    game_blitz = game_mode_blitz.init_game(start_game_blitz)

    assert game_blitz.is_blitz() == True

    for player in game_blitz.get_players():
        assert game_blitz.get_clock().get_timer(player).get_remaining_time() == start_game_blitz.get_blitz_time()[player.get_id()] * 1000
