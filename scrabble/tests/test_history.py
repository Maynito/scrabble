from scrabble.Model.History import History
from scrabble.Model.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Direction import Direction

def test_history():
    """Test the History class."""
    
    history = History()
    history_bis = History()
    assert history == history_bis
    
    assert history.get_last_action() == None
    

    
    