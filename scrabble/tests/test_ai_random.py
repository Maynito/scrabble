from scrabble.Model.AI.Ai_random import RandomAI

from scrabble.Model.AI.SearchWord import SearchWord


from scrabble.Model.Letter import Letter

from scrabble.Model.Rack import Rack

from scrabble.Model.Dictionary import Dictionary

from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.Action.WordPlacement import WordPlacement

from scrabble.Model.Action.Direction import Direction

def test_ai_random():

    game_mode = ClassicGameMode()
    start_game = StartGame()
    game = game_mode.init_game(start_game)

    random_ai = RandomAI({}, game_mode)
    assert random_ai.get_name() == "RandomAI"

    #todo test get_action