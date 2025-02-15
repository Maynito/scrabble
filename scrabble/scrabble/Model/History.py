from scrabble.Model.Action import Action
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Player import Player
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Letter import Letter

class History:
    """This class represents the game history.
    """
    
    def __init__(self, history_dict : dict = None):
        """Constructor method"""
        
        self._historyStack = []
        if history_dict is not None:
            self._history_from_dict(history_dict)
    
    def _isEmpty(self) -> bool:
        """This method checks if the history is empty.
        
        :return: True if the history is empty, False otherwise
        :rtype: bool
        """
        return len(self._historyStack) == 0
    
    def _get_last_action(self) -> Action:
        """This method returns the last action from the history.
        
        :return: the last action
        :rtype: Action
        """
        if self._isEmpty():
            return None
        return self._historyStack[-1]
    
    def _remove_last_action(self) -> None:
        """This method removes the last action from the history.
        
        :return: None
        """
        if not self._isEmpty():
            self._historyStack.pop()
    
    def add_word_placement(self, playerID : int, word: list[Letter], x: int, y: int, direction: Direction, blank_positions: list[int], drawn_letters: list[Letter]) -> None:
        """This method adds a word placement to the history.
        
        :param playerID: the ID of the player who placed the word
        :type playerID: int
        :param word: the word placed
        :type word: list[Letter]
        :param x: the x coordinate of the word
        :type x: int
        :param y: the y coordinate of the word
        :type y: int
        :param direction: the direction of the word
        :type direction: Direction
        :param blank_positions: the positions of the blank tiles
        :type blank_positions: list[int]
        :param drawn_letters: the letters drawn by the player after the word placement
        :type drawn_letters: list[Letter]
        :return: None
        """
        
        action = (playerID, ActionType.WORD_PLACEMENT, word, x, y, direction.name , blank_positions, drawn_letters)
        self._historyStack.append(action)
        
    def add_trade_letters(self, playerID : int, IniLetters: list[Letter], NewLetters: list[Letter]) -> None:
        """This method adds a trade letters to the history.
        
        :param playerID: the ID of the player who traded the letters
        :type playerID: int
        :param IniLetters: the initial letters
        :type IniLetters: list[Letter]
        :param NewLetters: the new letters
        :type NewLetters: list[Letter]
        :return: None
        """
        action = (playerID, ActionType.TRADE_LETTERS, IniLetters, NewLetters)
        self._historyStack.append(action)
        
    def add_pass(self, playerID : int) -> None:
        """This method adds a pass to the history.
        
        :param playerID: the ID of the player who passed
        :type playerID: int
        :return: None
        """
        action = (playerID, ActionType.PASS)
        self._historyStack.append(action)
        
    def add_surrender(self, playerID : int) -> None:
        """This method adds a surrender to the history.
        
        :param playerID: the ID of player who surrendered
        :type playerID: int
        :return: None
        """
        action = (playerID, ActionType.SURRENDER)
        self._historyStack.append(action)
    
    def to_dict(self) -> dict:
        """This method returns the history as a dictionary.
        
        :return: the history as a dictionary
        :rtype: dict
        """
        dict = {}
        
        for i in range(len(self._historyStack)):
            if (self._historyStack[i][1] == ActionType.WORD_PLACEMENT):
                word = {}
                drawn_letters = {}
                for j in range (len(self._historyStack[i][2])):
                    word[j] = {
                        "letter" : self._historyStack[i][2][j].get_letter(),
                        "value" : self._historyStack[i][2][j].get_value(),
                        "blank" : self._historyStack[i][2][j].is_blank()
                    }
                for j in range (len(self._historyStack[i][7])):
                    drawn_letters[j] = {
                        "letter" : self._historyStack[i][7][j].get_letter(),
                        "value" : self._historyStack[i][7][j].get_value(),
                        "blank" : self._historyStack[i][7][j].is_blank()
                    }
                dict[i] = {
                    "action" : "word_placement",
                    "playerID" : self._historyStack[i][0],
                    "word" : word,
                    "x" : self._historyStack[i][3],
                    "y" : self._historyStack[i][4],
                    "direction" : self._historyStack[i][5],
                    "blank_positions" : self._historyStack[i][6],
                    "drawn_letters" :  drawn_letters
                }
            elif (self._historyStack[i][1] == ActionType.TRADE_LETTERS):
                ini_letters = {}
                new_letters = {}
                for j in range (len(self._historyStack[i][2])):
                    ini_letters[j] = {
                        "letter" : self._historyStack[i][2][j].get_letter(),
                        "value" : self._historyStack[i][2][j].get_value(),
                        "blank" : self._historyStack[i][2][j].is_blank()
                    }
                    
                for j in range (len(self._historyStack[i][3])):
                    new_letters[j] = {
                        "letter" : self._historyStack[i][3][j].get_letter(),
                        "value" : self._historyStack[i][3][j].get_value(),
                        "blank" : self._historyStack[i][3][j].is_blank()
                    }
                    
                dict[i] = {
                    "action" : "trade_letters",
                    "playerID" : self._historyStack[i][0],
                    "initial_letters" : ini_letters,
                    "new_letters" : new_letters
                }
            elif (self._historyStack[i][1] == ActionType.PASS):
                dict[i] = {
                    "action" : "pass",
                    "playerID" : self._historyStack[i][0]
                }
            elif (self._historyStack[i][1] == ActionType.SURRENDER):
                dict[i] = {
                    "action" : "surrender",
                    "playerID" : self._historyStack[i][0]
                }
                
        return dict
    
    def _list_letter_from_dict(self, dict : dict) -> list[Letter]:
        """This method converts a dict to a list of letters.
        """
        list = []
        for key in dict:
            list.append(Letter(dict[key]["letter"], dict[key]["value"], dict[key]["blank"]))
        return list
    
    def _history_from_dict(self, dict: dict) -> None:
        """This method creates a history from a dictionary.
        
        :param dict: the dictionary to convert
        :type dict: dict
        :return: None
        """
        for key in dict:
            if dict[key]["action"] == "word_placement":
                word = self._list_letter_from_dict(dict[key]["word"])
                direction = Direction[dict[key]["direction"]]
                drawn_letters = self._list_letter_from_dict(dict[key]["drawn_letters"])
                self.add_word_placement(dict[key]["playerID"], word, dict[key]["x"], dict[key]["y"], direction, dict[key]["blank_positions"], drawn_letters)
            elif dict[key]["action"] == "trade_letters":
                self.add_trade_letters(dict[key]["playerID"], dict[key]["initial_letters"], dict[key]["new_letters"])
            elif dict[key]["action"] == "pass":
                self.add_pass(dict[key]["playerID"])
            elif dict[key]["action"] == "surrender":
                self.add_surrender(dict[key]["playerID"])
    
    def __str__(self):
        return "History(" + str(self._historyStack) + ")"
    
    def __eq__(self, other):
        if isinstance(other, History):
            if len(self._historyStack) != len(other._historyStack):
                return False
            
            for i in range(len(self._historyStack)):
                if self._historyStack[i] != other._historyStack[i]:
                    return False
                
            return True
        
        return False
    
    def __ne__ (self, other):
        return not self.__eq__(other)
    
    