from scrabble.utils import printDebug, printVerbose
from scrabble.Model.GameMode import GameMode
from scrabble.Model.Game import Game


class SuperGameMode(GameMode):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self):
        """Constructor method"""
        super().__init__()

        printDebug("SuperGameMode created")

    def init_game(self) -> Game:
        """This method initializes the game.

        :return: The game
        :rtype: Game
        """
        assert False, "Not implemented yet"








