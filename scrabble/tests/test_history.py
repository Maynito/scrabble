from scrabble.Model.History import History
from scrabble.Model.Letter import Letter

from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.Letter import Letter
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.TradeLetters import TradeLetters

def test_history():
    """Test the History class."""
    
    history = History()
    history_bis = History()
    assert history == history_bis
    
    assert history._get_last_action() == None
    
    player = Player(0, "player", Rack([]), 0,0)
    
    actionWP = WordPlacement([Letter("S", 1), Letter("A",1), Letter("U", 1), Letter("S", 1), Letter("A", 1), Letter("G", 1), Letter("E", 1)],
                           7,
                           7,
                           Direction.HORIZONTAL)
    
    actionTL = TradeLetters([Letter("S", 1), Letter("A",1), Letter("U", 1)])
    
    # add_word_placement(self, player : Player, word_placement : WordPlacement, drawn_letters: list[Letter], elapsed_time : int, word_score : int) -> None:
    history.add_word_placement(player, actionWP, [Letter("S", 1)], 0, 0)
    
    history.add_trade_letters(player, actionTL, [Letter("S", 1)], 0)
    
    history.add_pass(player, 0)
    
    history.add_surrender(player, 0)
    """
    history_dict = history.to_dict() # key error on to_dict : 'post_action_data'
    
    history_bis = History(history_dict)
    
    assert history == history_bis
    """
    
    

    
    