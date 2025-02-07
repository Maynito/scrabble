from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.Game import Game


class SuperGameMode(GameMode):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self, options: dict[str, any] = {}):
        """Constructor method"""
        assert isinstance(options, dict), "options must be a dictionary"
        super().__init__(options)

    def init_game(self, start_game: StartGame) -> Game:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game
        :rtype: Game
        """
        assert isinstance(start_game, StartGame), "start_game must be a StartGame object"

        assert False, "Not implemented yet"








