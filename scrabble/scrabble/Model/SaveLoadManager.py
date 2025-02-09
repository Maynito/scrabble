import json
import os

from scrabble.Model.Model import Model

from scrabble.Model.Game import Game
from scrabble.Model.Tile import Tile
from scrabble.Model.Board import Board
from scrabble.Model.Player import Player
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Letter import Letter
from scrabble.Model.Rack import Rack
from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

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
            path = os.path.join(project_dir,"resources/saves/ScrabblePythonSave.json")
        else :
            filename, ext = os.path.splitext(path)
            if os.path.isdir(path):
                path = path + "ScrabblePythonSave.json"
            elif not ext == ".json" :
                path = filename + ".json"

        if os.path.exists(path) :
            path = self._get_unique_filename(path)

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
            "bag" : self._bag_to_dict(game.get_bag()),
            "dictionary" : game.get_dictionary().get_path()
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

        file = open(path, 'r')
        table = json.load(file)
        if table is None:
            assert False, "File not found"

        gamemode = None
        if table["game_mode"] == "ClassicGameMode":
            gamemode = ClassicGameMode()

        model = Model(gamemode)

        game = Game(
            self._dict_to_board(table["game"]["board"]),
            [self._dict_to_player(player) for player in table["game"]["players"]],
            self._dict_to_bag(table["game"]["bag"]),
            Dictionary(table["game"]["dictionary"])
        )

        game.set_current_player(self._dict_to_player(table["game"]["current_player"]))

        model.set_game(game)
        return model

    def _get_unique_filename(self, path : str):
        """This method build a unique name for a file

        :param path: The path of the file we want to make unique
        :type path: str
        :return: A unique name for a file
        :rtype: str
        """

        assert isinstance(path, str)

        filename, ext = os.path.splitext(path)

        counter = 1
        new_path = filename

        while os.path.exists(new_path + ext):
            new_path = f"{filename}({counter})"
            counter += 1

        return new_path + ext
    
    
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
    
    def _bag_to_dict(self, bag: BagOfLetters) -> list[dict]:
        """This method converts a BagOfLetters to a dictionary.
        
        :param bag: The bag to convert
        :type bag: BagOfLetters
        :return: The converted bag
        :rtype: list[dict]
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


    def _dict_to_board(self, table : dict) -> Board:
        """This method converts a dictionary to a board.

        :param table: The dictionary to convert
        :type table: dict
        :return: The converted dictionary
        :rtype: Board
        """
        # table = table["game"]["board"]
        assert isinstance(table, dict)

        width = table["width"]
        height = table["height"]

        board = Board(width, height)

        for x in range(width) :
            for y in range(height) :
                case = table["grid"][x][y]
                if case["tile"]["letter"] is not None :
                    letter = Letter(case["tile"]["letter"]["letter"], case["tile"]["letter"]["value"])
                else:
                    letter = None
                tile = Tile(letter, case["tile"]["word_multiplier"], case["tile"]["letter_multiplier"])

                board.set_tile(x, y, tile)

        return board


    def _dict_to_player(self, table : dict) -> Player:
        """This method converts a dictionary to a Player.

        :param table: The dictionary to convert
        :type table: dict
        :return: The converted dict
        :rtype: Player
        """

        assert isinstance(table, dict)

        rack = []
        for letter in table["rack"]:
            rack.append(
                Letter(
                    letter["letter"]["letter"],
                    letter["letter"]["value"]
                )
            )

        player = Player(
            table["id"],
            table["name"],
            Rack(rack),
            table["score"],
            table["nb_skips"]
        )

        player.set_surrendered(bool(table["surrendered"]))

        return player


    def _dict_to_bag(self, table : list[dict]) -> BagOfLetters:
        """This method converts a list of dictionary to a BagOfLetters.

        :param table: The bag to convert
        :type table: list[dict]
        :return: The converted list
        :rtype: BagOfLetters
        """

        assert isinstance(table, list)

        bag = []

        for letter in table:
            bag.append(
                Letter(
                    letter["letter"]["letter"],
                    letter["letter"]["value"]
                )
            )

        return BagOfLetters(bag)