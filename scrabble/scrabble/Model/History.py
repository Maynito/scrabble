from scrabble.Model.Action import Action
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Player import Player
from scrabble.Model.Action.ActionType import ActionType

class History:
    """This class represents the game history.
    """
    
    def __init__(self):
        """Constructor method"""
        
        self.historyStack = []
        
    def stack_action(self, action : Action) -> None:
        """This method adds an action to the history.
        
        :param action: the action to add
        :type action: Action
        :return: None
        """
        self.historyStack.append(action)
        
    def unstack_action(self) -> None:
        """This method removes the last action from the history.
        
        :return: the last action
        :rtype: Action
        """
        self.historyStack.pop()
        
    def isEmpty(self) -> bool:
        """This method checks if the history is empty.
        
        :return: True if the history is empty, False otherwise
        :rtype: bool
        """
        return len(self.historyStack) == 0
        
    def get_last_action(self) -> Action:
        """This method returns the last action from the history.
        
        :return: the last action
        :rtype: Action
        """
        if self.isEmpty():
            return None
        return self.historyStack[-1]
    
    def save_WordPlacement_as_json(self, player : Player, word: str, x: int, y: int, direction: Direction, blank_positions: list[int]) -> dict:
        """This method saves the WordPlacement as a json format
        """
        return {"player": player.get_id(), 
                "action_type" : ActionType.WORD_PLACEMENT,
                "word": word,
                "x": x,
                "y": y,
                "direction": direction,
                "blank_positions": blank_positions
                }
    
    def save_TradeLetters_as_json(self, player : Player, IniLetters: list[str], NewLetters: list[str]) -> dict:
        """This method saves the TradeLetters as a json format
        """
        return {"player": player.get_id(),
                "action_type" :  ActionType.TRADE_LETTERS,
                "initial_letters": IniLetters,
                "new_letters": NewLetters
                }
        
    def save_Pass_as_json(self, player : Player) -> dict:
        """This method saves the Pass as a json format
        """
        return {"player": player.get_id(),
                "action_type" : ActionType.PASS
                }
        
    def save_Surrender_as_json(self, player : Player) -> dict:
        """This method saves the Surrender as a json format
        """
        return {"player": player.get_id(),
                "action_type" : ActionType.SURRENDER
                }
    
    def __str__(self):
        return "History(" + str(self.historyStack) + ")"
    
    def __eq__(self, other):
        if isinstance(other, History):
            if len(self.historyStack) != len(other.historyStack):
                return False
            
            for i in range(len(self.historyStack)):
                if self.historyStack[i] != other.historyStack[i]:
                    return False
                
            return True
        
        return False
    
    def __ne__ (self, other):
        return not self.__eq__(other)
    
    