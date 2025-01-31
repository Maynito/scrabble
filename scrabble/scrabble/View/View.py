from abc import ABC, abstractmethod
from scrabble.utils import printDebug, printVerbose
from scrabble.Communication.Communication import Communication



class View(ABC):
    """This class represents the view of the game. It contains the communication.

    :param communication: The communication of the view.
    :type communication: Communication
    """

    def __init__(self, communication: Communication):
        self.communication = communication

        printDebug("View created: " + str(self))

    @abstractmethod
    def run(self):
        """This method runs the view."""
        pass

    def __str__(self):
        return "View(" + str(self.communication) + ")"