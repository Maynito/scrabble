import os
from scrabble.services.options_parser import get_default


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
                "ai_modes" in config and
                "ai_options" in config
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
    assert config_test1["ai_modes"] == ["random", "random"]
    assert config_test1["ai_options"] == []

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








