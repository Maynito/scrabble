import os
from unittest.mock import patch

from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.services.GlobalSettings import GlobalSettings
from scrabble.services.options_parser import get_default, parse_args_to_get_gs_sg_ct


def test_get_default():

    def check_all_keys(config):
        assert (
            "game_language" in config and
            "game_path" in config and
            "game_mode" in config and
            "dictionary_path" in config and
            "nb_player" in config and
            "player_names" in config and
            "blitz" in config and
            "blitz_time" in config and
            "player_ai" in config and
            "ai_modes" in config
        )

    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    RESOURCES_DIR = os.path.join(SCRIPT_DIR, 'resources')
    CONFIGS_DIR = os.path.join(RESOURCES_DIR, 'configs')

    # Test with default file
    default_config = get_default()
    check_all_keys(default_config)

    # Test with custom file
    config_test1 = get_default(os.path.join(CONFIGS_DIR, '.config_test1'))
    check_all_keys(config_test1)
    assert config_test1["game_language"] == "fr"
    assert config_test1["game_path"] is None
    assert config_test1["game_mode"] == "classic"
    assert config_test1["dictionary_path"] is None
    assert config_test1["nb_player"] == 3
    assert config_test1["player_names"] == ["Alice", "Bob", "Charlie"]
    assert config_test1["blitz"] == False
    assert config_test1["blitz_time"] == [42, 69]
    assert config_test1["player_ai"] == [1, 3]
    assert config_test1["ai_modes"] == [['random', {}], ['random', {}]]

    try:
        get_default(os.path.join(CONFIGS_DIR, '.config_test2'))
        assert False
    except:
        pass

    try:
        get_default(os.path.join(CONFIGS_DIR, '.config_test3'))
        assert False
    except:
        pass

    try:
        get_default(os.path.join(CONFIGS_DIR, '.sdfgsdfg'))
        assert False
    except:
        pass


def test_parser():

    TEST_PATH = os.path.dirname(os.path.realpath(__file__))
    RESOURCES_PATH = os.path.join(TEST_PATH, "resources")
    SAVES_PATH = os.path.join(RESOURCES_PATH, "saves")
    save_1_path = os.path.join(SAVES_PATH, "save_test_1.txt")

    with patch("sys.argv", ["main.py",
                            save_1_path,
                            "--debug",
                            "--language", "fr",
                            "--blitz",
                            "--blitz-time", "42", "69", "666",
                            "--players", "3",
                            "--players-names", "Alice", "Bob", "Charlie",
                            "--game-mode", "super",
                            "--dictionary", "path/to/dictionary.txt",
                            "--ai", "2",
                            "--ai-modes", "random", "{}",
                            ]):

        global_settings, start_game, contest = parse_args_to_get_gs_sg_ct()
        global_settings: GlobalSettings = global_settings
        start_game: StartGame = start_game

        assert global_settings.is_debug()
        assert not global_settings.is_verbose()

        assert contest is None

        assert start_game.get_game_path() == save_1_path
        assert start_game.get_game_language() == "fr"
        assert start_game.is_blitz()
        assert start_game.get_blitz_time() == [42, 69, 666]
        assert start_game.get_nb_players() == 3
        assert start_game.get_player_names() == ["Alice", "Bob", "Charlie"]
        assert start_game.get_game_mode() == GameModeType.SUPER
        assert start_game.get_dictionary_path() == "path/to/dictionary.txt"
        assert start_game.get_player_ai() == [2]
        assert start_game.get_ai_modes() == [(AiType.RANDOM, {}, 5000)]


    with patch("sys.argv", ["main.py",
                            "--verbose",
                            "--contest", save_1_path, "tactical", "{difficulty: 1}",
                            ]):

        global_settings, start_game, contest = parse_args_to_get_gs_sg_ct()
        global_settings: GlobalSettings = global_settings
        start_game: StartGame = start_game

        assert not global_settings.is_debug()
        assert global_settings.is_verbose()

        assert start_game is None

        assert contest.get_game_path() == save_1_path
        assert contest.get_ai_mode() == (AiType.TACTICAL, {"difficulty": 1}, 5000)


