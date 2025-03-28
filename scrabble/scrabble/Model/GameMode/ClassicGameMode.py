from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.GameMode.GameModeType import GameModeType


class ClassicGameMode(GameMode):
    """This interface represents the classic game mode."""

    def __init__(self, options: dict[str, any] = {}):
        """Constructor method"""
        super().__init__(options)

    def get_type(self) -> GameModeType:
        """This method returns the type of the game mode.

        :return: The type of the game mode
        :rtype: GameModeType
        """
        return GameModeType.CLASSIC

    def __str__(self):
        return "ClassicGameMode"










