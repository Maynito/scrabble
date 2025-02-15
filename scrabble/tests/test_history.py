from scrabble.Model.History import History
from scrabble.Model.Letter import Letter

from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.Letter import Letter


def test_history():
    """Test the History class."""
    
    history = History()
    history_bis = History()
    assert history == history_bis
    
    assert history._get_last_action() == None
    
    player = Player(0, "player", Rack([]), 0)
    
    action = (0, ActionType.WORD_PLACEMENT,"sausage", 7, 7, "HORIZONTAL", [], ["s", "a", "u", "s", "a", "g", "e"])
    action2 = (0,ActionType.TRADE_LETTERS, ["a", "b", "c"], ["d", "e", "f"])
    action3 = (0, ActionType.PASS)
    action4 = (0, ActionType.SURRENDER)
    
    history.add_word_placement(player, [Letter("S", 1), Letter("A",1), Letter("U", 1), Letter("S", 1), Letter("A", 1), Letter("G", 1), Letter("E", 1)], 7, 7, Direction.HORIZONTAL, [], [Letter("E", 1)])
    
    # assert history._get_last_action() == action
    
    # history.add_trade_letters(player, ["a", "b", "c"], ["d", "e", "f"])
    
    # assert history._get_last_action() == action2
    
    # assert history._get_last_action() != action
    
    # history._remove_last_action()
    
    # assert history._get_last_action() == action
    
    # history._remove_last_action()
    
    # assert history._get_last_action() == None
    
    # history.add_pass(player)
    
    # assert history._get_last_action() == action3
    
    # history.add_surrender(player)
    
    # assert history._get_last_action() == action4
    
    
    
    history_dict = history.to_dict()
    
    history_bis = History(history_dict)
    
    assert history._get_last_action() == history_bis._get_last_action()
    assert history == history_bis
    
    
    

    
    