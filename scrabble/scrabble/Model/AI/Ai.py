from abc import ABC, abstractmethod

from scrabble.Model.Action.Action import Action
from scrabble.Model.Game import Game


class Ai(ABC):
    """
    Abstract class for AI.
    """

    @abstractmethod
    def get_name(self) -> str:
        """
        Returns the name of the AI.
        """
        pass

    @abstractmethod
    def get_action(self, game: Game) -> Action:
        """
        Returns the AI action.
        """
        pass