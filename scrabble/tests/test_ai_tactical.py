import os

from scrabble.Model.AI.Ai_tactical import TacticalAI

from scrabble.Model.AI.SearchWord import SearchWord

from scrabble.Model.Action.ActionType import ActionType

from scrabble.Model.Letter import Letter

from scrabble.Model.Rack import Rack

from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.Action.WordPlacement import WordPlacement

from scrabble.Model.Action.Direction import Direction


def test_ai_tactical():

    SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
    SCRABBLE_PATH = os.path.dirname(SCRIPT_PATH)
    TEST_PATH = os.path.join(SCRABBLE_PATH, "tests")
    RESOURCES_PATH = os.path.join(TEST_PATH, "resources")
    DICT_PATH = os.path.join(RESOURCES_PATH, "dictionaries")

    game_mode = ClassicGameMode()
    # dictionary_path=os.path.join(DICT_PATH, "test1.txt")
    start_game = StartGame(
        dictionary_path=os.path.join(DICT_PATH, "test3.txt"))
    game = game_mode.init_game(start_game)

    tactical_ai_normal = TacticalAI({}, game_mode)
    assert tactical_ai_normal.get_name() == "TacticalAI (normal)"

    tactical_ai_easy = TacticalAI({"difficulty": 0}, game_mode)
    assert tactical_ai_easy.get_name() == "TacticalAI (easy)"

    tactical_ai_hard = TacticalAI({"difficulty": 2}, game_mode)
    assert tactical_ai_hard.get_name() == "TacticalAI (hard)"

    easy_action = tactical_ai_easy.get_action(game)
    normal_action = tactical_ai_normal.get_action(game)
    hard_action = tactical_ai_hard.get_action(game)

    if easy_action.get_action_type() == ActionType.WORD_PLACEMENT:
        assert game_mode.is_action_valid(easy_action, game)
    if normal_action.get_action_type() == ActionType.WORD_PLACEMENT:
        assert game_mode.is_action_valid(normal_action, game)
    if hard_action.get_action_type() == ActionType.WORD_PLACEMENT:
        assert game_mode.is_action_valid(hard_action, game)
