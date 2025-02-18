import json
import os
import time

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
    
    def save(self, model: Model, path: str = None) -> bool:
        """This method saves the model to a file.
        
        :param model: The model to save
        :type model: Model
        :param path: The filename to save the model to
        :type path: str
        :return: None
        """

        assert isinstance(model, Model)
        assert isinstance(path, str | None)

        SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
        SCRABBLE_PATH = os.path.dirname(SCRIPT_PATH)
        RESOURCES_PATH = os.path.join(SCRABBLE_PATH, "resources")
        SAVE_PATH = os.path.join(RESOURCES_PATH, "saves")

        def _get_default_filename():
            date_time = time.strftime("%Y%m%d-%H%M%S")
            return f"ScrabbleSave_{date_time}.json"


        if path is None:
            path = os.path.join(SAVE_PATH, _get_default_filename())
        else :
            filename, ext = os.path.splitext(path)
            if os.path.isdir(path):
                path = os.path.join(path, _get_default_filename())
            elif ext == ".txt":
                return self._save_to_ascii(model, path)
            elif not ext == ".json" :
                path += ".json"

        if os.path.exists(path) :
            path = self._get_unique_filename(path)

        try:
            file = open(path, "w")
        except:
            return False
            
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

        try:
            json.dump(table, file)
        except:
            return False
        
        file.close()

        return True
        
    def load(self, path: str) -> Model | None:
        """This method loads a model from a file.
        
        :param path: The filename to load the model from
        :type path: str
        :return: The loaded model
        :rtype: Model | None
        """

        assert isinstance(path, str | None)

        try:
            file = open(path, 'r')
            table = json.load(file)
            if table is None:
                return None
        except:
            return None

        game_mode = None
        if table["game_mode"] == "ClassicGameMode":
            game_mode = ClassicGameMode()


        if game_mode is None :
            return None


        model = Model(game_mode)

        game = Game(
            self._dict_to_board(table["game"]["board"]),
            [self._dict_to_player(player) for player in table["game"]["players"]],
            self._dict_to_bag(table["game"]["bag"]),
            Dictionary(table["game"]["dictionary"])
        )

        game.set_current_player(self._dict_to_player(table["game"]["current_player"]))

        model.set_game(game)
        return model


    def _save_to_ascii(self, model: Model, path: str = None) -> bool:
        """This method saves the model to a file in ascii.

        :param model: The model to save
        :type model: Model
        :param path: The filename to save the model to
        :type path: str
        :return: None
        """
        assert isinstance(model, Model)
        assert isinstance(path, str | None)

        game = model.get_game()

        try :
            file = open(path, "w")
        except :
            return False

        file.write(f"{game.get_current_player().get_id()} # Current Player\n")
        file.write("# Players scores\n")

        for player in game.get_players() :
            file.write(f"{player.get_id()} {player.get_score()}\n")

        file.write("# The board :\n")
        board = game.get_board()
        for i in range(board.get_height()):
            for j in range(board.get_width()):
                tile = board.get_tile(j, i)
                if tile.is_empty():
                    file.write("_ ")
                else:
                    file.write(f"{tile.get_letter().get_letter()} ")
            file.write("\n")

        # add history

        return True

    def _load_from_ascii(self):
        pass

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
                        "value" : tile.get_letter().get_value(),
                        "blank" : tile.get_letter().is_blank()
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
                    "value" : letter.get_value(),
                    "blank" : letter.is_blank()
                }
            })        
        
        player_dict = {
            "id" : player.get_id(),
            "name" : player.get_name(),
            "rack" : rack_dict,
            "score" : player.get_score(),
            "nb_skips" : player.get_nb_skips(),
            "surrendered" : player.get_surrendered(),
            "rank" : player.get_rank()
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
        for letter in bag.get_letters():
            bag_dict.append({
                "letter" : {
                    "letter" : letter.get_letter(),
                    "value" : letter.get_value(),
                    "blank" : letter.is_blank()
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
                    letter = Letter(case["tile"]["letter"]["letter"], case["tile"]["letter"]["value"], case["tile"]["letter"]["blank"])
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
                    letter["letter"]["value"],
                    letter["letter"]["blank"]
                )
            )

        player = Player(
            table["id"],
            table["name"],
            Rack(rack),
            table["score"],
            table["nb_skips"]
        )
        rank = table["rank"]
        if rank != -1 :
            player.set_rank(rank)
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
                    letter["letter"]["value"],
                    letter["letter"]["blank"]
                )
            )

        return BagOfLetters(bag)