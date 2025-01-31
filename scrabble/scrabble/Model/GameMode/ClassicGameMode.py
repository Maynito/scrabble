from scrabble.utils import printDebug, printVerbose
from scrabble.Model.GameMode.GameMode import GameMode


class ClassicGameMode(GameMode):
    """This interface represents the classic game mode."""

    def __init__(self):
        """Constructor method"""
        super().__init__()
        printDebug("ClassicGameMode created")

    def __str__(self):
        return "ClassicGameMode"










