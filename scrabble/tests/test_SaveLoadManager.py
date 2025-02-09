import os

from scrabble.Model.Model import Model
from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode
from scrabble.Model.SaveLoadManager import SaveLoadManager
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter
from scrabble.Model.Board import Board
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.Game import Game

def test_SaveManager():
    """ tests for the save function """
    model = Model(ClassicGameMode())
    start_game = StartGame(player_names=["player1", "player2"])
    model.set_game(model.get_game_mode().init_game(start_game))
    
    model.get_game().get_board().set_tile(7,7,Tile(Letter('A',5), 11, 3))
    model.get_game().get_board().set_tile(7,8,Tile(Letter('B',5), 11, 3))
    model.get_game().get_board().set_tile(7,9,Tile(Letter('C',5), 11, 3))
    model.get_game().get_board().set_tile(7,10,Tile(Letter('D',5), 11, 3))
    
    save_load_manager = SaveLoadManager()

    # clear the test folder
    folder = "resources/test_saves/"
    if os.path.exists(folder) :
        for file in os.listdir(folder) :
            os.remove(os.path.join(folder, file))

    # save_load_manager.save(model)
    # how test that ?

    save_load_manager.save(model, "resources/test_saves/")
    assert os.path.exists("resources/test_saves/ScrabblePythonSave.json")

    save_load_manager.save(model, "resources/test_saves/test_no_ext")
    assert os.path.exists("resources/test_saves/test_no_ext.json")

    save_load_manager.save(model, "resources/test_saves/test_json.json")
    assert os.path.exists("resources/test_saves/test_json.json")

    save_load_manager.save(model, "resources/test_saves/test_no_json.txt")
    assert os.path.exists("resources/test_saves/test_no_json.json")

    save_load_manager.save(model, "resources/test_saves/test_same_name.json")
    assert os.path.exists("resources/test_saves/test_same_name.json")
    save_load_manager.save(model, "resources/test_saves/test_same_name.json")
    assert os.path.exists("resources/test_saves/test_same_name(1).json")


def test_LoadManager():
    """ tests for the load function """

    model = Model(ClassicGameMode())
    start_game = StartGame(player_names=["player1", "player2"])
    model.set_game(model.get_game_mode().init_game(start_game))

    model.get_game().get_board().set_tile(7, 7, Tile(Letter('A', 5), 11, 3))
    model.get_game().get_board().set_tile(7, 8, Tile(Letter('B', 5), 11, 3))
    model.get_game().get_board().set_tile(7, 9, Tile(Letter('C', 5), 11, 3))
    model.get_game().get_board().set_tile(7, 10, Tile(Letter('D', 5), 11, 3))

    save_load_manager = SaveLoadManager()

    path = "resources/test_saves/test_to_load.json"

    save_load_manager.save(model, path)

    model_load = save_load_manager.load(path)

    assert model == model_load