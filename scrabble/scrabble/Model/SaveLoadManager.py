import json
import os

from scrabble.Model.Model import Model

from scrabble.Model.Game import Game
from scrabble.Model.Tile import Tile
from scrabble.Model.Board import Board
from scrabble.Model.Player import Player
from scrabble.Model.BagOfLetters import BagOfLetters

class SaveLoadManager:
    """This class represents the 
    """
    
    def save(self, model: Model, path: str = None) -> None:
        """This method saves the model to a file.
        
        :param model: The model to save
        :type model: Model
        :param path: The filename to save the model to
        :type path: str
        :return: None
        """

        assert isinstance(model, Model)
        assert isinstance(path, str | None)

        if path is None:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            project_dir = os.path.dirname(os.path.dirname(script_dir))
            path = os.path.join(project_dir, "resources/saves/save.json")
        
        file = open(path, "w")
        if file is None:
            assert False, "File not found"
            
        table = {}
        
        table["game_mode"] = str(model.get_game_mode())
        
        game = model.get_game()
        
        table["game"] = {
            "board" : self._board_to_dict(game.get_board()),
            "current_player" : self._player_to_dict(game.get_current_player()),
            "players" : [self._player_to_dict(player) for player in game.get_players()],
            "bag" : self._bag_to_dict(game.get_bag())
        }
        
        json.dump(table, file)
        
        file.close()
        
    def load(self, path: str) -> Model:
        """This method loads a model from a file.
        
        :param path: The filename to load the model from
        :type path: str
        :return: The loaded model
        :rtype: Model
        """

        assert isinstance(path, str | None)
        
        return None
    
    
    def _board_to_dict(self, board: Board) -> dict:
        """This method converts a board to a dictionary.
        
        :param board: The board to convert
        :type board: Board
        :return: The converted board
        :rtype: dict
        """

        assert isinstance(board, Board)
        
        dict_board = {
            "width" : board.get_width(),
            "height" : board.get_height()
        }
        
        grid = []
        
        for x in range(board.get_width()):
            row = []
            for y in range(board.get_height()):
                tile = board.get_tile(x, y)
                
                if tile is None:
                    row.append({
                        "tile" : None
                    })
                    continue
                
                letter = None
                if not tile.is_empty() :
                    letter = {
                        "letter" : tile.get_letter().get_letter(),
                        "value" : tile.get_letter().get_value()
                    }
                row.append({
                    "tile" : { 
                        "letter" : letter,
                        "word_multiplier" : tile.get_word_multiplier(),
                        "letter_multiplier" : tile.get_letter_multiplier()
                    }
                })
                    
            grid.append(row)
                
        dict_board["grid"] = grid
        
        return dict_board
    
    def _player_to_dict(self, player: Player) -> dict:
        """This method converts a player to a dictionary.
        
        :param player: The player to convert
        :type player: Player
        :return: The converted player
        :rtype: dict
        """

        assert isinstance(player, Player)

        rack_dict = []
        for letter in player.get_rack():
            rack_dict.append({
                "letter" : {
                    "letter" : letter.get_letter(),
                    "value" : letter.get_value()
                }
            })        
        
        player_dict = {
            "id" : player.get_id(),
            "name" : player.get_name(),
            "rack" : rack_dict,
            "score" : player.get_score(),
            "nb_skips" : player.get_nb_skips(),
            "surrendered" : player.get_surrendered()
        }
        
        return player_dict
    
    def _bag_to_dict(self, bag: BagOfLetters) -> dict:
        """This method converts a BagOfLetters to a dictionary.
        
        :param bag: The bag to convert
        :type bag: BagOfLetters
        :return: The converted bag
        :rtype: dict
        """

        assert isinstance(bag, BagOfLetters)
        
        bag_dict = []
        for tile in bag.get_letters():
            bag_dict.append({
                "letter" : {
                    "letter" : tile.get_letter(),
                    "value" : tile.get_value()
                }
            })
        
        return bag_dict