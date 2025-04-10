
from scrabble.Model.AI.AiType import AiType



class Contest:
    """
    This class represents a contest in the Scrabble game.
    It's for asking to the AI given, the best move to play on the game given (by game path).

    :param game_path: The path to the game
    :type game_path: str
    :param ai_mode: The AI to use with its options and the reflexion time
    :type ai_mode: tuple[AiType, dict[str, any], int]
    """

    def __init__(self, game_path: str, ai_mode: tuple[AiType, dict[str, any]]):
        assert isinstance(game_path, str), "game_path must be a str"
        assert isinstance(ai_mode, tuple), "ai_mode must be a tuple"
        assert len(ai_mode) == 3, "ai_mode must be a tuple of length 2"
        assert isinstance(ai_mode[0], AiType), "ai_mode[0] must be an AiType"
        assert isinstance(ai_mode[1], dict), "ai_mode[1] must be a dict"
        assert isinstance(ai_mode[2], int), "ai_mode[2] must be an int"
        self._game_path = game_path
        self._ai_mode = ai_mode


    def get_game_path(self) -> str:
        """This method returns the game path.
        :return: The game path
        :rtype: str"""
        return self._game_path

    def get_ai_mode(self) -> tuple[AiType, dict[str, any], int]:
        """This method returns the AI with its options.
        :return: The AI with its options
        :rtype: tuple[AiType, dict[str, any], int]"""
        return self._ai_mode


    def __str__(self):
        return "Contest(" + str(self._game_path) + ", " + str(self._ai_mode) + ")"