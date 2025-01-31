from scrabble.utils import printDebug, printVerbose
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.Game import Game


class SuperGameMode(GameMode):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self):
        """Constructor method"""
        super().__init__()

        printDebug("SuperGameMode created")

    def init_game(self, start_game: StartGame) -> Game:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game
        :rtype: Game
        """
        assert False, "Not implemented yet"








