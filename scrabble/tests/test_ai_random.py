import os

from scrabble.Model.AI.Ai_random import RandomAI

from scrabble.Model.AI.SearchWord import SearchWord
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType

from scrabble.Model.Letter import Letter

from scrabble.Model.Rack import Rack

from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.Action.WordPlacement import WordPlacement

from scrabble.Model.Action.Direction import Direction


def test_ai_random():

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

    random_ai = RandomAI({}, game_mode)
    assert random_ai.get_name() == "RandomAI"

    action = random_ai.get_action(game)
    if action.get_action_type() == ActionType.WORD_PLACEMENT:
        assert game_mode.is_action_valid(action, game)
