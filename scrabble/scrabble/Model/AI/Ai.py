from abc import ABC, abstractmethod

from scrabble.Model.AI.AiType import AiType
from scrabble.Model.Action.Action import Action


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
    def get_action(self, game: 'Game') -> Action:
        """
        Returns the AI action.
        """
        pass

    @abstractmethod
    def get_options(self) -> dict[str, any]:
        """
        Returns the AI options.
        """
        pass

    @abstractmethod
    def get_type(self) -> AiType:
        """
        Returns the type of the AI.
        """
        pass
