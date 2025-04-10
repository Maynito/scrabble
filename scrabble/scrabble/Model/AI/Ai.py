from abc import ABC, abstractmethod

from scrabble.Model.AI.AiType import AiType
from scrabble.Model.Action.Action import Action


class Ai(ABC):
    """
    Abstract class for AI.
    """


    def __init__(self, max_reflexion_time: int = 5000):
        """
        Constructor for the AI class.
        :param max_reflexion_time: The maximum reflexion time in milliseconds.
        :type max_reflexion_time: int
        """
        assert isinstance(max_reflexion_time, int), "max_reflexion_time must be an int"
        self._max_reflexion_time = max_reflexion_time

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

    def get_max_reflexion_time(self) -> int:
        """
        Returns the maximum reflexion time in milliseconds.

        :return: The maximum reflexion time in milliseconds
        :rtype: int
        """
        return self._max_reflexion_time


