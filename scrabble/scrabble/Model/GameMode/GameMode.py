from scrabble.Model.Game import Game
from scrabble.Model.Player import Player
from scrabble.Model.Action import Action
from scrabble.Model.GameMode.EndType import EndType


class GameMode:
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self):
        """Constructor method"""
        assert self.__class__ != GameMode, "You cannot create an instance of GameMode"

    def init_game(self) -> Game:
        """This method initializes the game.

        :return: The game
        :rtype: Game
        """
        assert False, "Not implemented yet"


    def is_action_valid(self, action: Action, game: Game) -> bool:
        """This method checks if an action is valid.

        :param action: The action to check
        :type action: Action
        :param game: The game
        :type game: Game
        :return: True if the action is valid, False otherwise
        :rtype: bool
        """
        assert False, "Not implemented yet"

    def apply_action(self, action: Action, game: Game) -> None:
        """This method applies an action to the game.

        :param action: The action to apply
        :type action: Action
        :param game: The game
        :type game: Game
        :return: None
        """
        assert False, "Not implemented yet"

    def get_next_player(self, game: Game) -> Player:
        """This method returns the next player.

        :param game: The game
        :type game: Game
        :return: The next player
        :rtype: Player
        """
        assert False, "Not implemented yet"

    def is_game_over(self, game: Game) -> EndType:
        """This method checks if the game is over.

        :param game: The game
        :type game: Game
        :return: True if the game is over, False otherwise
        :rtype: bool
        """
        assert False, "Not implemented yet"

    def end_game(self, game: Game, end_type: EndType) -> None:
        """This method ends the game.

        :param game: The game
        :type game: Game
        :param end_type: The end type
        :type end_type: EndType
        :return: None
        """
        assert False, "Not implemented yet"







