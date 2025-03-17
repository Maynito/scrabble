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
            return f"ScrabbleSave_{date_time}.txt"


        if path is None:
            path = os.path.join(SAVE_PATH, _get_default_filename())
        else :
            filename, ext = os.path.splitext(path)
            if os.path.isdir(path):
                path = os.path.join(path, _get_default_filename())
            elif not ext == ".txt" :
                path += ".txt"

        if os.path.exists(path) :
            path = self._get_unique_filename(path)

        try:
            file = open(path, "w")
        except:
            return False

        file.write("# ScrabbleGameMode\n")

        game_mode = model.get_game_mode()

        file.write(str(game_mode) + "\n")

        file.write("# Game\n")

        game = model.get_game()

        if game is not None:
            self._save_game(file, game)





















        file.close()

        return False
        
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
        except:
            return None

        model = None
        for line in file:
            objects = line.split(" ")
            if objects[0] == "#":
                match objects[1]:
                    case "ScrabbleGameMode":
                        line = file.readline()
                        if line == "ClassicGameMode\n":
                            game_mode = ClassicGameMode()
                        model = Model(game_mode)
                    case "Game":
                        pass






        return Model

   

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


    def _save_game(self, file, game: Game):
        """This method saves a game to a file

        :param file: The file to write to
        :type file: file
        :param game: The game to save
        :type game: Game
        :return: None
        """

        assert isinstance(game, Game)

        file.write("# Players\n")

        for player in game.get_players():
            self._save_player(file, player)

        file.write("# CurrentPlayer\n")

        self._save_player(file, game.get_current_player())

        file.write("# Board\n")

        self._save_board(file, game.get_board())

        file.write("# BagOfLetters\n")

        self._save_bag_of_letters(file, game.get_bag())

        file.write("# Dictionary\n")

        self._save_dictionary(file, game.get_dictionary())

        file.write("# History\n")

        self._save_history(file, game.get_history())

        file.write("# Clock\n")



    def _save_player(self, file, player: Player):
        """This method saves a player to a file
        
        :param file: The file to write to
        :type file: file
        :param player: The player to save
        :type player: Player
        :return: None
        """

        assert isinstance(player, Player)
        
        id = player.get_id()
        name = player.get_name()
        score = player.get_score()
        nb_skips = player.get_nb_skips()
        surrendered = player.is_surrendered()
        rank = player.get_rank()

        file.write(f"{id} {name} {score} {nb_skips} {surrendered} {rank}\n")

        rack = player.get_rack()
        rack_letters = rack.get_letters()

        str_rack = ""

        for letter in rack_letters:
            str_rack += letter.get_letter() + "," + str(letter.get_value()) + "," + str(letter.is_blank()) + " "



        file.write(f"{str_rack}\n")




    def _save_board(self, file, board: Board):
        """This method saves a board to a file

        :param file: The file to write to
        :type file: file
        :param board: The board to save
        :type board: Board
        :return: None
        """
        
        assert isinstance(board, Board)

        height = board.get_height()
        width = board.get_width()

        file.write(f"{height} {width}\n")

        for i in range(width):
            for j in range(height):
                tile = board.get_tile(i, j)

                if tile.is_empty():
                    letter = "None"    
                else:
                    board_letter = tile.get_letter()
                    letter = board_letter.get_letter() + "," + str(board_letter.get_value()) + "," + str(board_letter.is_blank())

                file.write(f"{letter};{tile.get_word_multiplier()};{tile.get_letter_multiplier()} ")

            file.write("\n")

    def _save_bag_of_letters(self, file, bag_of_letters: BagOfLetters):
        """This method saves a bag of letters to a file

        :param file: The file to write to
        :type file: file
        :param bag_of_letters: The bag of letters to save
        :type bag_of_letters: BagOfLetters
        :return: None
        """ 

        assert isinstance(bag_of_letters, BagOfLetters)

        letters = bag_of_letters.get_letters()

        str_letters = ""

        for letter in letters:
            if letter.is_blank():
                str_letters += "?"
            str_letters += letter.get_letter() + "," + str(letter.get_value()) + "," + str(letter.is_blank()) + " "

        file.write(f"{str_letters}\n")

    def _save_dictionary(self, file, dictionary: Dictionary):
        """This method saves a dictionary to a file

        :param file: The file to write to
        :type file: file
        :param dictionary: The dictionary to save
        :type dictionary: Dictionary
        :return: None
        """
        
        assert isinstance(dictionary, Dictionary)

        get_path = dictionary.get_path()
        get_lang = dictionary.get_lang()

        file.write(f"{get_path} {get_lang}\n")
        

    def _save_history(self, file, history):
        """This method saves the history to a file

        :param file: The file to write to
        :type file: file
        :param history: The history to save
        :type history: History
        :return: None
        """

        pass












    
    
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

        
