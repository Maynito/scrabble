from scrabble.Model.Game import Game
from scrabble.Model.GameMode.GameMode import GameMode

class Model:
    """This class represents the model of the game. It contains the game and the game mode.

    :param game_mode: The game mode of the game.
    :type game_mode: GameMode
    """

    def __init__(self, game_mode: GameMode):
        """Constructor method"""
        assert isinstance(game_mode, GameMode), "game_mode must be a GameMode object"
        self.game_mode = game_mode
        self.game = None

    def get_game(self) -> Game:
        """This method returns the game.

        :return: The game
        :rtype: Game
        """
        return self.game

    def set_game(self, game: Game) -> None:
        """This method sets the game.

        :param game: The game
        :type game: Game
        """
        assert isinstance(game, Game), "game must be a Game object"
        self.game = game

    def get_game_mode(self) -> GameMode:
        """This method returns the game mode.

        :return: The game mode
        :rtype: GameMode
        """
        return self.game_mode

    def __str__(self):
        return "Model(" + str(self.game) + ", " + str(self.game_mode) + ")"
    
    def __eq__(self, other):
        if isinstance(other, Model):
            return self.game == other.game and str(self.game_mode) == str(other.game_mode) #todo str maybe not the best
        return False