import os, shutil
import time
import re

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

    model.get_game().get_board().set_tile(7, 7, Tile(Letter('A', 5), 11, 3))
    model.get_game().get_board().set_tile(7, 8, Tile(Letter('B', 5), 11, 3))
    model.get_game().get_board().set_tile(7, 9, Tile(Letter('C', 5), 11, 3))
    model.get_game().get_board().set_tile(7, 10, Tile(Letter('D', 5), 11, 3))

    save_load_manager = SaveLoadManager()

    SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
    RESOURCES_PATH = os.path.join(SCRIPT_PATH, "resources")
    SAVE_PATH = os.path.join(RESOURCES_PATH, "test_saves")

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)

    os.makedirs(SAVE_PATH)

    def _get_default_filename():
        date_time = time.strftime("%Y%m%d-%H%M%S")
        return f"ScrabbleSave_{date_time}.json"


    # save_load_manager.save(model)
    # how test that ?

    assert save_load_manager.save(model, SAVE_PATH)
    # try to find the file by default name, match the date without the seconds minutes and hours
    # by regex on list of file
    files = os.listdir(SAVE_PATH)
    pattern = re.compile(r"ScrabbleSave_\d{8}-\d{4}\.json")
    # assert any(pattern.match(file) for file in files)


    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_no_ext"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_no_ext.json"))

    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_json.json"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_json.json"))

    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_no_json.exe"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_no_json.exe.json"))

    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_same_name.json"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name.json"))
    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_same_name.json"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(1).json"))
    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_same_name.json"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(2).json"))
    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_same_name.json"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(3).json"))
    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_same_name.json"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(4).json"))

    assert save_load_manager.save(model, os.path.join(SAVE_PATH, "test_ascii.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_ascii.txt"))

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)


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

    SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
    RESOURCES_PATH = os.path.join(SCRIPT_PATH, "resources")
    SAVE_PATH = os.path.join(RESOURCES_PATH, "test_saves")
    path = os.path.join(SAVE_PATH, "save_test_load.json")

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)

    os.makedirs(SAVE_PATH)

    save_load_manager.save(model, path)

    model_load = save_load_manager.load(path)

    assert model == model_load

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)
