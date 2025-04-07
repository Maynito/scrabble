from abc import ABC, abstractmethod

from scrabble.Communication.Communication import Communication
from scrabble.services.Logger import Logger


class View(ABC):
    """This class represents the view of the game. It contains the communication.

    :param communication: The communication of the view.
    :type communication: Communication
    :param logger: The logger to use
    :type logger: Logger
    """

    def __init__(self, communication: Communication, logger: Logger):
        assert isinstance(
            communication, Communication), "communication must be a Communication object"
        assert isinstance(logger, Logger), "logger must be a Logger object"
        self._communication = communication
        self._logger = logger

    @abstractmethod
    def run(self):
        """This method runs the view."""
        pass

    def __str__(self):
        return "View(" + str(self._communication) + ")"
