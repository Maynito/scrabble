from scrabble.utils import printDebug, printVerbose

class Save:

    """This class represents a request to save the game.

    :param path: The path where to save the game.
    :type path: str
    """

    def __init__(self, path: str):
        self.path = path

        printDebug("Save created: " + str(self))

    def get_path(self) -> str:
        """This method returns the path where to save the game.

        :return: The path where to save the game
        :rtype: str
        """
        return self.path

    def __str__(self):
        return "Save(" + str(self.path) + ")"