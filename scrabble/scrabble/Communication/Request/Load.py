from scrabble.utils import printDebug, printVerbose

class Load:

    """This class represents a request to load the game.

    :param path: The path where to load the game.
    :type path: str
    """

    def __init__(self, path: str):
        self.path = path

        printDebug("Load created: " + str(self))

    def get_path(self) -> str:
        """This method returns the path where to load the game.

        :return: The path where to load the game
        :rtype: str
        """
        return self.path

    def __str__(self):
        return "Load(" + str(self.path) + ")"