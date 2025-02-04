from scrabble.Model.GameMode.GameMode import GameMode


class ClassicGameMode(GameMode):
    """This interface represents the classic game mode."""

    def __init__(self, options: dict[str, any] = {}):
        """Constructor method"""
        super().__init__(options)

    def __str__(self):
        return "ClassicGameMode"










