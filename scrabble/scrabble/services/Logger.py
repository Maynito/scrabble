from scrabble.services.GlobalSettings import GlobalSettings


class Logger:

    """This class represents a logger. It logs messages to the console.

    :param settings: The global settings
    :type settings: GlobalSettings
    :param file_path: The path of the log file (default: None)
    :type file_path: str
    """

    def __init__(self, settings: GlobalSettings, file_path: str = None):
        """Constructor method"""
        assert isinstance(
            settings, GlobalSettings), "settings must be a GlobalSettings object"
        assert file_path is None or isinstance(
            file_path, str), "file_path must be a str"
        self._settings = settings
        self._file_path = file_path

    def log(self, level: str, message: str):
        """This method logs a message with the given level.

        :param level: The level of the message
        :type level: str
        :param message: The message to log
        :type message: str
        """
        assert isinstance(level, str), "level must be a string"
        assert isinstance(message, str), "message must be a string"
        if level not in ["debug", "verbose"]:
            raise ValueError("The level must be 'debug' or 'verbose'")

        if not isinstance(message, str):
            raise ValueError("The message must be a string")
        if self._file_path:
            with open(self._file_path, "a") as file:
                file.write(f"[{level}] {message}\n")
        else:
            print(f"[{level}] {message}")

    def debug(self, message: str):
        """This method logs a debug message if debug mode is enabled.

        :param message: The message to log
        :type message: str
        """
        assert isinstance(message, str), "message must be a string"

        if self._settings.is_debug():
            self.log("debug", message)

    def verbose(self, message: str):
        """This method logs a verbose message if verbose mode is enabled.

        :param message: The message to log
        :type message: str
        """
        assert isinstance(message, str), "message must be a string"

        if self._settings.is_verbose():
            self.log("verbose", message)
