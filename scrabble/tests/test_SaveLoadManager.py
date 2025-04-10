import os
import shutil
import time
import re

from scrabble.Model.Model import Model
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.GameMode.SuperGameMode import SuperGameMode

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode
from scrabble.Model.SaveLoadManager import SaveLoadManager
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter


from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.Action import Action

from scrabble.Model.AI.AiType import AiType


def test_SaveManager():
    """ tests for the save function """
    model = Model(ClassicGameMode())
    start_game = StartGame(player_names=["player1", "player2"], player_ai=[
                           1], ai_modes=[(AiType.TACTICAL, {"difficulty": 2}, 5000)])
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
        return f"ScrabbleSave_{date_time}.txt"

    # save_load_manager.save(model)
    # how test that ?

    assert save_load_manager.save(model, SAVE_PATH)
    # try to find the file by default name, match the date without the seconds minutes and hours
    # by regex on list of file
    files = os.listdir(SAVE_PATH)
    pattern = re.compile(r"ScrabbleSave_\d{8}-\d{4}\.txt")
    # assert any(pattern.match(file) for file in files)

    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_no_ext"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_no_ext.txt"))

    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_txt.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_txt.txt"))

    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_no_txt.exe"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_no_txt.exe.txt"))

    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_same_name.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name.txt"))
    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_same_name.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(1).txt"))
    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_same_name.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(2).txt"))
    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_same_name.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(3).txt"))
    assert save_load_manager.save(
        model, os.path.join(SAVE_PATH, "test_same_name.txt"))
    assert os.path.exists(os.path.join(SAVE_PATH, "test_same_name(4).txt"))

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)


def test_LoadManager():
    """ tests for the load function """

    model = Model(ClassicGameMode())
    start_game = StartGame(
        nb_players=4,
        player_names=["player1", "player2", "player3", "player4"],
        blitz=True,
        blitz_time=[5555, 9000, 1, 3000],
        player_ai=[1, 2],
        ai_modes=[(AiType.TACTICAL, {"difficulty": 2}, 5000), (AiType.RANDOM, {}, 5000)]
    )
    model.set_game(model.get_game_mode().init_game(start_game))

    for player in model.get_game().get_players():
        for letter in player.get_rack().get_letters():
            model.get_game().get_bag().add(letter)
            player.get_rack().remove(letter)

    ################################ PASS ##################################

    pass_action = Action(ActionType.PASS)
    assert model.get_game_mode().is_action_valid(pass_action, model.get_game())
    model.get_game_mode().apply_action(pass_action, model.get_game())

    ################################ SURRENDER ##################################

    surrender_action = Action(ActionType.SURRENDER)
    assert model.get_game_mode().is_action_valid(surrender_action, model.get_game())
    model.get_game_mode().apply_action(surrender_action, model.get_game())
    next = model.get_game_mode().get_next_player(model.get_game())
    model.get_game().set_current_player(next)

    ################################ WORD PLACEMENT ##################################

    word = [Letter('A', 1), Letter('R', 1), Letter('T', 1)]

    for elt in word:
        model.get_game().get_bag().remove(elt)
        model.get_game().get_current_player().get_rack().add(elt)

    indices = [0, 1, 2]
    word_placements = WordPlacement(word, indices, 7, 7, Direction.VERTICAL)

    word_action = Action(ActionType.WORD_PLACEMENT, word_placements)

    assert model.get_game_mode().is_action_valid(word_action, model.get_game())
    model.get_game_mode().apply_action(word_action, model.get_game())

    ################################ TRADE LETTERS ##################################

    letters_to_give = [Letter('L', 1), Letter('J', 8), Letter('Q', 10)]
    tradequest = TradeLetters(letters_to_give)
    letters_to_receive = [Letter('Z', 10), Letter('W', 4), Letter('K', 5)]

    for elt in letters_to_receive:
        model.get_game().get_bag().add(elt)

    for elt in letters_to_give:
        model.get_game().get_current_player().get_rack().add(elt)

    trade_action = Action(ActionType.TRADE_LETTERS, tradequest)
    assert model.get_game_mode().is_action_valid(trade_action, model.get_game())
    model.get_game_mode().apply_action(trade_action, model.get_game())

    ################################ TIME OUT ##################################

    model.get_game().get_history().add_timeout(
        model.get_game().get_current_player(), 123456)

    save_load_manager = SaveLoadManager()

    SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
    RESOURCES_PATH = os.path.join(SCRIPT_PATH, "resources")
    SAVE_PATH = os.path.join(RESOURCES_PATH, "test_saves")
    path = os.path.join(SAVE_PATH, "save_test_load.txt")

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)

    os.makedirs(SAVE_PATH)

    save_load_manager.save(model, path)

    model_load = save_load_manager.load(path)

    save_load_manager.save(model_load, os.path.join(
        SAVE_PATH, "load_test_save.txt"))

    model_double_load = save_load_manager.load(
        os.path.join(SAVE_PATH, "load_test_save.txt"))

    assert model == model_load

    assert model == model_double_load

    ################################ UNDO ##################################

    for _ in range(5):
        model.get_game().get_history().undo(model.get_game())

    save_load_manager.save(model, os.path.join(
        SAVE_PATH, "load_test_save_undo.txt"))

    model_undo = save_load_manager.load(
        os.path.join(SAVE_PATH, "load_test_save_undo.txt"))

    assert model == model_undo

    ################################ SUPERSCRABBLE ##################################

    super_model = Model(SuperGameMode())
    start_game = StartGame(
        nb_players=4,
        player_names=["toto", "steve", "josé*84", "Théo Grandsart"],
        blitz=True,
        blitz_time=[12, 7896, 753159, 88446600],
        player_ai=[1, 2],
        ai_modes=[(AiType.TACTICAL, {"difficulty": 0}, 5000), (AiType.RANDOM, {}, 5000)],
        game_language="fr",
    )
    super_model.set_game(super_model.get_game_mode().init_game(start_game))

    path = os.path.join(SAVE_PATH, "save_test_super_load.txt")

    save_load_manager.save(super_model, path)

    super_model_load = save_load_manager.load(path)

    assert super_model == super_model_load

    # clear the test folder
    if os.path.exists(SAVE_PATH):
        shutil.rmtree(SAVE_PATH)
