class GlobalSettings:
    """This class stores the global settings of the game.

        :param verbose: Enable verbose logging, defaults to False
        :type verbose: bool
        :param debug: Enable debug mode, defaults to False
        :type debug: bool
    """

    def __init__(self,verbose: bool = False,debug: bool = False):
        """Constructor method"""
        assert isinstance(verbose, bool), "verbose must be a bool"
        assert isinstance(debug, bool), "debug must be a bool"
        self._verbose = verbose
        self._debug = debug

    def get_verbose(self) -> bool:
        """This method returns the verbose setting.
        :return: The verbose setting
        :rtype: bool"""
        return self._verbose

    def get_debug(self) -> bool:
        """This method returns the debug setting.
        :return: The debug setting
        :rtype: bool"""
        return self._debug
