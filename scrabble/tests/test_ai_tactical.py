from scrabble.Model.AI.Ai_tactical import TacticalAI

from scrabble.Model.AI.SearchWord import SearchWord

from scrabble.Model.Letter import Letter

from scrabble.Model.Rack import Rack

from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.Action.WordPlacement import WordPlacement

from scrabble.Model.Action.Direction import Direction


def test_ai_tactical():
    game_mode = ClassicGameMode()
    start_game = StartGame()
    game = game_mode.init_game(start_game)

    tactical_ai_normal = TacticalAI({}, game_mode)
    assert tactical_ai_normal.get_name() == "TacticalAI (normal)"

    tactical_ai_easy = TacticalAI({"difficulty": 0}, game_mode)
    assert tactical_ai_easy.get_name() == "TacticalAI (easy)"

    tactical_ai_hard = TacticalAI({"difficulty": 2}, game_mode)
    assert tactical_ai_hard.get_name() == "TacticalAI (hard)"

    # todo test get_action