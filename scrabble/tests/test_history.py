from scrabble.Model.History import History
from scrabble.Model.Letter import Letter

from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.Letter import Letter
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Game import Game
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Board import Board
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.Tile import Tile
from scrabble.Model.Clock import Clock
from scrabble.Model.GameMode.EndType import EndType


def test_history():
    """Test the History class."""

    history = History()
    history_bis = History()
    assert history == history_bis

    board = Board(2, 2)
    board.set_tile(0, 0, Tile(None, 0, 0))
    board.set_tile(1, 0, Tile(None, 1, 0))
    board.set_tile(0, 1, Tile(None, 0, 1))
    board.set_tile(1, 1, Tile(None, 1, 1))

    letter_a = Letter("A", 1)
    letter_b = Letter("B", 1)
    ini_letters = [letter_a, letter_b]
    rack = Rack(ini_letters)

    letter_d = Letter("C", 1)
    letter_c = Letter("D", 1)
    bag = BagOfLetters([letter_d, letter_c])

    dictionary = Dictionary()

    player = Player(0, "player", rack, 0, 0)

    game = Game(board, [player], bag, dictionary, history)

    actionWP = WordPlacement([Letter("A", 1), Letter("B", 1)],
                             [0, 1],
                             0,
                             0,
                             Direction.HORIZONTAL)

    actionTL = TradeLetters([Letter("C", 1)])

    history.add_word_placement(player, actionWP, [Letter("C", 1)], 0, 0)

    history.add_trade_letters(player, actionTL, [Letter("D", 1)], 0)

    history.add_pass(player, 0)

    history.add_surrender(player, 0)

    history.add_timeout(player, 20)

    history.add_pass(player, 0)

    history.undo(game)

    assert history != history_bis

    history_dict = history.to_dict()

    history_bis = History(history_dict)

    assert history == history_bis

    # history to_dict structure :
    # {
    #     "history_stack": {
    #         "0": {
    #             "playerID": 0,
    #             "action": {
    #                 "action_type": "WORD_PLACEMENT",
    #                 "action_data": {
    #                     "word": {
    #                         "0": {"letter": "A", "value": 1},
    #                         "1": {"letter": "B", "value": 1}
    #                     },
    #                     "letter_index": [0, 1],
    #                     "x": 0,
    #                     "y": 0,
    #                     "direction": "HORIZONTAL"
    #                 }
    #             },
    #             "post_action_data": {
    #                 "elapsed_time": 0,
    #                 "drawn_letters": {
    #                     "0": {"letter": "C", "value": 1}
    #                 },
    #                 "word_score": 0
    #             }
    #         },
    #         "1": {
    #             "playerID": 0,
    #             "action": {
    #                 "action_type": "TRADE_LETTERS",
    #                 "action_data": {
    #                     "initial_letters": {
    #                         "0": {"letter": "C", "value": 1}
    #                     }
    #                 }
    #             },
    #             "post_action_data": {
    #                 "elapsed_time": 0,
    #                 "new_letters": {
    #                     "0": {"letter": "D", "value": 1}
    #                 }
    #             }
    #         },
    #         "2": {
    #             "playerID": 0,
    #             "action": {
    #                 "action_type": "PASS"
    #             },
    #             "post_action_data": {
    #                 "elapsed_time": 0
    #             }
    #         },
    #         "3": {
    #             "playerID": 0,
    #             "action": {
    #                 "action_type": "SURRENDER"
    #             },
    #             "post_action_data": {
    #                 "elapsed_time": 0,
    #                 "player_rank": 1  # Le rang attribué au joueur après sa reddition
    #             }
    #         },
    #         "4": {
    #             "playerID": 0,
    #             "action": {
    #                 "action_type": "TIMEOUT"
    #             },
    #             "post_action_data": {
    #                 "elapsed_time": 20
    #             }
    #         }
    #     },
    #     "redo_stack": {
    #         "0": {
    #             "playerID": 0,
    #             "action": {
    #                 "action_type": "PASS"
    #             },
    #             "post_action_data": {
    #                 "elapsed_time": 0
    #             }
    #         }
    #     }
    # }


def test_undo():
    """Test the undo methods of the History class."""

    board = Board(2, 2)
    board.set_tile(0, 0, Tile(None, 0, 0))
    board.set_tile(1, 0, Tile(None, 1, 0))
    board.set_tile(0, 1, Tile(None, 0, 1))
    board.set_tile(1, 1, Tile(None, 1, 1))
    assert board.is_blank()

    letter_y = Letter("Y", 1)
    letter_z = Letter("Z", 1)
    ini_letters = [letter_y, letter_z]
    rack = Rack(ini_letters)

    player = Player(0, "player", rack, 0, 1)
    player2 = Player(1, "player2", Rack([]), 0, 0)
    player.set_score(10)
    players_list = [player, player2]

    letter_a = Letter("A", 1)
    letter_b = Letter("B", 1)
    bag = BagOfLetters([letter_a, letter_b])

    dictionary = Dictionary()

    history = History()

    clock = Clock([100, 100], players_list)

    game = Game(board, players_list, bag, dictionary, history, clock)

    clock.start(player)

    letter_c = Letter("C", 1)
    letter_d = Letter("D", 1)

    actionWP = WordPlacement([letter_c, letter_d], [
                             0, 1], 0, 0, Direction.HORIZONTAL)
    history.add_word_placement(player, actionWP, [letter_y, letter_z], 20, 2)

    history.undo(game)
    assert history._get_last_action() == None
    assert player.get_rack().get_letters() == [letter_c, letter_d]
    assert board.is_blank()
    assert player.get_score() == 8
<<<<<<< HEAD
    assert game.get_bag().get_letters() == [letter_a, letter_b, letter_y, letter_z]
    assert game.get_clock().get_timer(player).get_remaining_time() >= (100 * 1000) + 18
    assert game.get_clock().get_timer(player).get_remaining_time() <= (100 * 1000) + 20
    
=======
    assert game.get_bag().get_letters() == [
        letter_a, letter_b, letter_y, letter_z]
    assert game.get_clock().get_timer(player).get_remaining_time() == (100 * 1000) + 20

>>>>>>> a0123ceb405763eece31851eead22e921090d67c
    actionTL = TradeLetters([letter_a, letter_b])
    history.add_trade_letters(player, actionTL, [letter_c, letter_d], 0)

    history.undo(game)
    assert player.get_rack().get_letters() == [letter_a, letter_b]
    assert bag.get_letters() == [letter_y, letter_z, letter_c, letter_d]

    history.add_pass(player, 0)
    history.undo(game)
    assert player.get_nb_skips() == 0

    history.add_surrender(player, 0)
    history.undo(game)
    assert player.is_surrendered() == False
    assert player.get_rank() == -1
<<<<<<< HEAD
            
    history.add_timeout(player, 0)
    history.undo(game)
    
    players_score = [player.get_score() for player in players_list]
    for player in players_list:
        rack_score = 0
        for letter in player.get_rack().get_letters():
            rack_score += letter.get_value()
        players_score[player.get_id()] += rack_score
        
    game.set_end(EndType.FINAL_PLAY)
    history.add_end_game(players_list, EndType.FINAL_PLAY)
    history.undo(game)
    assert game.get_end() == EndType.NOT_ENDED
    for player in players_list:
        assert player.get_score() == players_score[player.get_id()]
        
    
=======

    history.add_timeout(player, 0)
    history.undo(game)

>>>>>>> a0123ceb405763eece31851eead22e921090d67c
    # test undo current player
    game.set_current_player(player)
    actionWP2 = WordPlacement([], [], 0, 0, Direction.HORIZONTAL)
    history.add_word_placement(player2, actionWP2, [], 0, 0)
    history.add_pass(player, 0)
    history.add_surrender(player2, 0)

    assert game.get_current_player() == player
    history.undo(game)
    assert game.get_current_player() == player2
    history.undo(game)
    assert game.get_current_player() == player
    history.undo(game)
    assert game.get_current_player() == player2


def test_redo():
    """Test the redo methods of the History class."""

    board = Board(2, 2)
    board.set_tile(0, 0, Tile(None, 0, 0))
    board.set_tile(1, 0, Tile(None, 1, 0))
    board.set_tile(0, 1, Tile(None, 0, 1))
    board.set_tile(1, 1, Tile(None, 1, 1))
    assert board.is_blank()

    letter_y = Letter("Y", 1)
    letter_z = Letter("Z", 1)
    ini_letters = [letter_y, letter_z]
    rack = Rack(ini_letters)

    player = Player(0, "player", rack, 0, 1)
    player2 = Player(1, "player2", Rack([]), 0, 0)
    player.set_score(10)
    players_list = [player, player2]

    letter_a = Letter("A", 1)
    letter_b = Letter("B", 1)
    bag = BagOfLetters([letter_a, letter_b])

    dictionary = Dictionary()

    history = History()

    clock = Clock([100, 100], players_list)

    game = Game(board, players_list, bag, dictionary, history, clock)

    letter_c = Letter("C", 1)
    letter_d = Letter("D", 1)

    history.add_timeout(player, 0)
    history.add_surrender(player, 0)
    history.add_pass(player, 0)
    actionTL = TradeLetters([letter_y, letter_z])
    history.add_trade_letters(player, actionTL, [letter_c, letter_d], 0)
    actionWP = WordPlacement([letter_c, letter_d], [
                             0, 1], 0, 0, Direction.HORIZONTAL)
    history.add_word_placement(player, actionWP, [letter_y, letter_z], 20, 2)

    history.undo(game)
    history.undo(game)
    history.undo(game)
    history.undo(game)
    history.undo(game)

    history.redo(game)
    # timeout action nothing to do

    history.redo(game)
    assert player.is_surrendered() == True

    history.redo(game)
    assert player.get_nb_skips() == 1

    history.redo(game)
    assert player.get_rack().get_letters() == [letter_c, letter_d]
    assert bag.get_letters() == [letter_a, letter_b, letter_y, letter_z]

    history.redo(game)
    assert player.get_score() == 10
    assert board.get_tile(0, 0).get_letter() == letter_c
    assert board.get_tile(1, 0).get_letter() == letter_d
    assert board.get_tile(0, 1).get_letter() == None
    assert board.get_tile(1, 1).get_letter() == None
    assert game.get_bag().get_letters() == [letter_a, letter_b]
    assert player.get_rack().get_letters() == [letter_y, letter_z]
    assert game.get_clock().get_timer(player).get_remaining_time() == 100 * 1000
    
    players_score = [player.get_score() for player in players_list]
        
    game.set_end(EndType.FINAL_PLAY)
    history.add_end_game(players_list, EndType.FINAL_PLAY)
    history.undo(game)
    assert game.get_end() == EndType.NOT_ENDED
    history.redo(game)
    assert game.get_end() == EndType.FINAL_PLAY
    for player in players_list:
        assert player.get_score() == players_score[player.get_id()]

    # test redo current player
    game.set_current_player(player)
    actionWP2 = WordPlacement([], [], 0, 0, Direction.HORIZONTAL)
    history.add_word_placement(player2, actionWP2, [], 0, 0)

    assert game.get_current_player() == player
    history.undo(game)
    assert game.get_current_player() == player2
    history.redo(game)
    assert game.get_current_player() == player

    # test redo clear

    assert len(history._redoStack) == 0
    history.add_word_placement(player2, actionWP2, [], 0, 0)
    history.add_word_placement(player2, actionWP2, [], 0, 0)
    history.add_word_placement(player2, actionWP2, [], 0, 0)
    history.undo(game)
    history.undo(game)
    assert len(history._redoStack) == 2
    history.add_word_placement(player2, actionWP2, [], 0, 0)
    assert len(history._redoStack) == 0
