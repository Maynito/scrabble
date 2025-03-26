from copy import deepcopy
from scrabble.Model.History import History
from scrabble.Model.Letter import Letter

from scrabble.Model.Action.ActionType import ActionType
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

def test_history():
    """Test the History class."""
    
    history = History()
    history_bis = History()
    assert history == history_bis
    
    assert history._get_last_action() == None
    
    player = Player(0, "player", Rack([]), 0,0)
    
    actionWP = WordPlacement([Letter("S", 1), Letter("A",1), Letter("U", 1), Letter("S", 1), Letter("A", 1), Letter("G", 1), Letter("E", 1)],
                           [0, 1, 2, 3, 4, 5, 6],
                           7,
                           7,
                           Direction.HORIZONTAL)
    
    actionTL = TradeLetters([Letter("S", 1), Letter("A",1), Letter("U", 1)])
    
    history.add_word_placement(player, actionWP, [Letter("S", 1)], 0, 0)
    
    history.add_trade_letters(player, actionTL, [Letter("S", 1)], 0)
    
    history.add_pass(player, 0)
    
    history.add_surrender(player, 0)
    
    history_dict = history.to_dict()
    
    history_bis = History(history_dict)
    
    assert history == history_bis
    
def test_undo():
    """Test the undo methods of the History class."""
    
    board = Board(2,2)
    board.set_tile(0, 0, Tile(None, 0, 0))
    board.set_tile(1, 0, Tile(None, 1, 0))
    board.set_tile(0, 1, Tile(None, 0, 1))
    board.set_tile(1, 1, Tile(None, 1, 1))
    assert board.is_blank()
    
    letter_y = Letter("Y", 1)
    letter_z = Letter("Z", 1)
    ini_letters = [letter_y, letter_z]
    rack = Rack(ini_letters)
    
    player = Player(0, "player", rack, 0,1)
    player2 = Player(1, "player2", Rack([]), 0,0)
    player.set_score(10)
    players_list = [player, player2]
    
    letter_a = Letter("A", 1)
    letter_b = Letter("B", 1)
    bag = BagOfLetters([letter_a, letter_b])
    
    dictionary = Dictionary()
    
    history = History()
    
    clock = Clock([100,100], players_list)
    
    game = Game(board, players_list, bag, dictionary, history, clock)
    
    letter_c = Letter("C", 1)
    letter_d = Letter("D", 1)
    
    actionWP = WordPlacement([letter_c, letter_d], [0,1], 0, 0, Direction.HORIZONTAL)
    history.add_word_placement(player, actionWP, [letter_y, letter_z], 20, 2)
    
    history.undo(game)
    assert history._get_last_action() == None
    assert player.get_rack().get_letters() == [letter_c, letter_d]
    assert board.is_blank()
    assert player.get_score() == 8
    assert game.get_bag().get_letters() == [letter_a, letter_b, letter_y, letter_z]
    assert game.get_clock().get_timer(player).get_remaining_time() == (100 + 20) * 1000
    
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
    
    # test undo current player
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
    
    board = Board(2,2)
    board.set_tile(0, 0, Tile(None, 0, 0))
    board.set_tile(1, 0, Tile(None, 1, 0))
    board.set_tile(0, 1, Tile(None, 0, 1))
    board.set_tile(1, 1, Tile(None, 1, 1))
    assert board.is_blank()
    
    letter_y = Letter("Y", 1)
    letter_z = Letter("Z", 1)
    ini_letters = [letter_y, letter_z]
    rack = Rack(ini_letters)
    
    player = Player(0, "player", rack, 0,1)
    player2 = Player(1, "player2", Rack([]), 0,0)
    player.set_score(10)
    players_list = [player, player2]
    
    letter_a = Letter("A", 1)
    letter_b = Letter("B", 1)
    bag = BagOfLetters([letter_a, letter_b])
    
    dictionary = Dictionary()
    
    history = History()
    
    clock = Clock([100,100], players_list)
    
    game = Game(board, players_list, bag, dictionary, history, clock)
    
    letter_c = Letter("C", 1)
    letter_d = Letter("D", 1)
    
    history.add_surrender(player, 0)
    history.add_pass(player, 0)
    actionTL = TradeLetters([letter_y, letter_z])
    history.add_trade_letters(player, actionTL, [letter_c, letter_d], 0)
    actionWP = WordPlacement([letter_c, letter_d], [0,1], 0, 0, Direction.HORIZONTAL)
    history.add_word_placement(player, actionWP, [letter_y, letter_z], 20, 2)
    
    history.undo(game)
    history.undo(game)
    history.undo(game)
    history.undo(game)
    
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
    
    # test redo current player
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
    
    
    
    
    
    
    
    
    

    
    