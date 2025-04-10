from scrabble.Model.AI.AiType import AiType
from scrabble.Model.GameMode.GameModeType import GameModeType


class StartGame:
    """This class represents a request to start the game.


    :param game_path: The game path to load. (optional) (ignore all other parameters, equal to load a game)
    :type game_path: str
    :param game_language: The game language. (default "en")
    :type game_language: str
    :param nb_players: The number of players. (default 2)
    :type nb_players: int
    :param player_names: The names of the players. (default [])
    :type player_names: list[str]
    :param blitz: Whether to play in blitz mode. (default False)
    :type blitz: bool
    :param blitz_time: The times in seconds for each player for the blitz mode. (default 1800 (30 minutes))
    :type blitz_time: list[int]
    :param game_mode: The game mode. (default "classic")
    :type game_mode: GameModeType
    :param game_mode_options: The options of the game mode. (default {})
    :type game_mode_options: dict[str, any]
    :param dictionary_path: The dictionary path to load. (optional)
    :type dictionary_path: str
    :param player_ai: The player AI. (default [])
    :type player_ai: list[int]
    :param ai_modes: The AI mode with its option and the max reflexion time in milliseconds.
    :type ai_modes: list[tuple[AiType, dict[str, any], int]]
    """

    def __init__(self, game_path: str = None, game_language: str = 'en', nb_players: int = 2,
                 player_names: list[str] = None, blitz: bool = False,
                 blitz_time: list[int] = None, game_mode: GameModeType = GameModeType.CLASSIC,
                 game_mode_options: dict[str, any] = None, dictionary_path: str = None, player_ai: list[int] = None,
                 ai_modes: list[tuple[AiType, dict[str, any], int]] = None):
        player_names = player_names or []
        blitz_time = blitz_time or []
        game_mode_options = game_mode_options or {}
        player_ai = player_ai or []
        ai_modes = ai_modes or []

        assert game_path is None or isinstance(
            game_path, str), "game_path must be a str"
        assert isinstance(game_language, str), "game_language must be a str"
        assert isinstance(nb_players, int), "nb_players must be a int"
        assert nb_players > 0, "nb_players must be a positive integer"
        assert isinstance(player_names, list) and all(isinstance(x, str)
                                                      for x in player_names), "player_names must be a list[str]"
        assert isinstance(blitz, bool), "blitz must be a int"
        assert isinstance(blitz_time, list) and all(isinstance(x, int)
                                                    for x in blitz_time), "blitz_time must be a list[int]"
        assert all(
            x > 0 for x in blitz_time), "blitz_time must be a list of positive integers"
        assert isinstance(
            game_mode, GameModeType), "game_mode must be a GameModeType"
        assert isinstance(game_mode_options,
                          dict), "game_mode_options must be a dict[str, any]"
        assert dictionary_path is None or isinstance(
            dictionary_path, str), "dictionary_path must be a str"
        assert isinstance(player_ai, list) and all(isinstance(x, int)
                                                   for x in player_ai), "player_ai must be a list[int]"
        assert all(
            x > 0 for x in player_ai), "player_ai must be a list of positive integers (player numbers, not index)"
        assert isinstance(ai_modes, list) and (ai_modes == [] or all(isinstance(x, tuple) and len(x) == 3
                                                                     and isinstance(x[0], AiType) and
                                                                     isinstance(x[1], dict) and
                                                                     isinstance(x[2], int) and x[2] > 0
                                                                     for x in
                                                                     ai_modes)), "ai_modes must be a list[tuple[AiType, dict[str, any]]]"
        assert len(player_ai) == len(
            ai_modes), "player_ai and ai_modes must have the same length"

        self._game_path = game_path
        self._game_language = game_language
        self._nb_players = nb_players
        self._player_names = player_names
        self._blitz = blitz
        self._blitz_time = blitz_time
        self._game_mode = game_mode
        self._game_mode_options = game_mode_options
        self._dictionary_path = dictionary_path
        self._player_ai = player_ai
        self._ai_modes = ai_modes

    def get_game_path(self) -> str:
        """This method returns the game path to load.

        :return: The game path to load
        :rtype: str
        """
        return self._game_path

    def get_game_language(self) -> str:
        """This method returns the game language.

        :return: The game language
        :rtype: str
        """
        return self._game_language

    def get_nb_players(self) -> int:
        """This method returns the number of players.

        :return: The number of players
        :rtype: int
        """
        return self._nb_players

    def get_player_names(self) -> list[str]:
        """This method returns the names of the players.

        :return: The names of the players
        :rtype: list[str]
        """
        return self._player_names

    def is_blitz(self) -> bool:
        """This method returns whether to play in blitz mode.

        :return: Whether to play in blitz mode
        :rtype: bool
        """
        return self._blitz

    def get_blitz_time(self) -> list[int]:
        """This method returns the time in seconds for the blitz mode.

        :return: The time in seconds for each player for the blitz mode
        :rtype: list[int]
        """
        return self._blitz_time

    def get_game_mode(self) -> GameModeType:
        """This method returns the game mode.

        :return: The game mode
        :rtype: GameModeType
        """
        return self._game_mode

    def get_game_mode_options(self) -> dict[str, any]:
        """This method returns the options of the game mode.

        :return: The options of the game mode
        :rtype: dict[str, any]
        """
        return self._game_mode_options

    def get_dictionary_path(self) -> str | None:
        """This method returns the dictionary path to load.

        :return: The dictionary path to load
        :rtype: str | None
        """
        return self._dictionary_path

    def get_player_ai(self) -> list[int]:
        """This method returns the player AI.

        :return: The player AI
        :rtype: list[int]
        """
        return self._player_ai

    def get_ai_modes(self) -> list[tuple[AiType, dict[str, any], int]]:
        """This method returns the AI mode.

        :return: The AI mode with its options.
        :rtype: list[tuple[AiType, dict[str, any], int]]
        """
        return self._ai_modes

    def __str__(self):
        return "StartGame(" + "game_path=" + str(self._game_path) + ", game_language=" + str(
            self._game_language) + ", nb_players=" + str(self._nb_players) + ", player_names=" + str(
            self._player_names) + ", blitz=" + str(self._blitz) + ", blitz_time=" + str(
            self._blitz_time) + ", game_mode=" + str(self._game_mode) + ", game_mode_options=" + str(
            self._game_mode_options) + ", dictionary_path=" + str(self._dictionary_path) + ", player_ai=" + str(
            self._player_ai) + ", ai_modes=" + str(self._ai_modes) + ")"
