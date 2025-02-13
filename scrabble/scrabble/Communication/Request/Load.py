

class Load:

    """This class represents a request to load the game.

    :param path: The path where to load the game.
    :type path: str
    """

    def __init__(self, path: str):
        assert isinstance(path, str), "path must be a str"
        self._path = path


    def get_path(self) -> str:
        """This method returns the path where to load the game.

        :return: The path where to load the game
        :rtype: str
        """
        return self._path

    def __str__(self):
        return "Load(" + str(self._path) + ")"