"""This module is responsible for parsing the command line options for the Scrabble game."""
import argparse
import json
import os
import sys

import scrabble
import scrabble.View.i18n as i18n
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.services.GlobalSettings import GlobalSettings
from scrabble.Communication.Request.Contest import Contest


def get_default(path: str = None) -> dict[str, any]:
    """This function returns the default options for the game, from the file .default_config .

    :param path: The path to the default configuration file (default: .default_config on main root)
    :type path: str

    :return: The default options for the game
    :rtype: dict[str, any]
    """
    if path is None:
        SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
        SCRABBLE_DIR = os.path.dirname(SCRIPT_DIR)
        DEFAULT_CONFIG_FILE = os.path.join(SCRABBLE_DIR, '.scrabblerc')
        path = DEFAULT_CONFIG_FILE

    default_config = {}
    try:
        with open(path, 'r') as file:
            default_config = json.load(file)
    except FileNotFoundError:
        print("Error: Default configuration file not found.", path, file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print("Error: Invalid default configuration file.", file=sys.stderr)
        sys.exit(1)

    try:
        assert (
            "game_language" in default_config and
            "game_path" in default_config and
            "game_mode" in default_config and
            "dictionary_path" in default_config and
            "nb_player" in default_config and
            "player_names" in default_config and
            "blitz" in default_config and
            "blitz_time" in default_config and
            "player_ai" in default_config and
            "ai_modes" in default_config
        )
    except:
        print("Error: Invalid default configuration file.", file=sys.stderr)
        exit(1)

    if not default_config["nb_player"] in [1, 2, 3, 4]:
        print("Error: Invalid default config number of players.", file=sys.stderr)
        sys.exit(1)
    if not default_config["game_mode"] in ["classic", "super"]:
        print("Error: Invalid default config game mode.", file=sys.stderr)
        sys.exit(1)
    if not default_config["game_language"] in i18n.LANGUAGES:
        print("Error: Invalid default config game language.", file=sys.stderr)
        sys.exit(1)

    return default_config


def parse_args_to_get_gs_sg_ct() -> (GlobalSettings, StartGame | None, Contest | None):
    """This function parses the command line options and returns the global settings and the game settings.

    :return: The global settings, the game settings and potentially a contest
    :rtype: (GlobalSettings, StartGame | None, Contest | None)
    """

    # Create an ArgumentParser object
    parser = argparse.ArgumentParser(
        description="Scrabble game for 2 to 4 players.",
        epilog="Usage example: scrabble -p 3 -pn Alice Bob Wall-E -l fr -b -t 1200"
    )

    # Add positional arguments
    parser.add_argument(
        'filename',
        nargs='?',
        help="Filename to load a saved game."
    )

    # Add options
    parser.add_argument(
        '-V', '--version',
        action='version',
        version=scrabble.__version__,
        help="Display the program version and exit."
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help="Display additional information during execution."
    )
    parser.add_argument(
        '-d', '--debug',
        action='store_true',
        help="Display debug information during execution."
    )
    parser.add_argument(
        '-l', '--language',
        choices=i18n.LANGUAGES,
        # default='en',
        help="Specify the game language (default: en)."
    )
    parser.add_argument(
        '-ll', '--list-languages',
        action='store_true',
        help="List supported languages."
    )
    parser.add_argument(
        '-b', '--blitz',
        action='store_true',
        help="Play in blitz mode with a time limit per player."
    )
    parser.add_argument(
        '-bt', '--blitz-time',
        nargs='+',
        type=int,
        help="Specify the time limits in seconds for each player in blitz mode (e.g., 1800 2500 6400)."
    )
    parser.add_argument(
        '-p', '--players',
        type=int,
        choices=[1, 2, 3, 4],
        # default=2,
        help="Specify the number of players for a game (1 to 4, default: 2)."
    )
    parser.add_argument(
        '-pn', '--players-names',
        nargs='+',
        type=str,
        help="Specify the names of the players."
    )
    parser.add_argument(
        '-gm', '--game-mode',
        type=str,
        choices=['classic', 'super'],
        # default='classic',
        help="Specify the game mode (classic or super, default: classic)."
    )
    parser.add_argument(
        '-D', '--dictionary',
        type=str,
        help="Specify a custom dictionary file."
    )
    parser.add_argument(
        '-a', '--ai',
        nargs='+',
        type=str,
        choices=['1', '2', '3', '4', 'A'],
        help="Run the program in AI mode for the specified player (1, 2, 3, 4, A for all, ex: --ai 1 3)."
    )
    parser.add_argument(
        '-g', '--gui',
        action='store_true',
        help="Launch the graphical interface."
    )
    parser.add_argument(
        '--ai-modes',
        nargs='+',
        type=str,
        help="""Specify AI modes and options. Format: mode_name options |||
        random: {} (no options) | 
        tactical: {difficulty:int[0-3]} |||
        (ex for 3 players ai: --ai-modes random '{}' tactical '{difficulty:0}' tactical '{difficulty:2}').
        """
    )

    parser.add_argument(
        '--ai-time',
        nargs='+',
        type=int,
        help="Specify the time limits in millisecond for each action for each AI player (e.g., 1800 2500 6400), default: 5000 ms for all."
    )

    parser.add_argument(
        '-c', '--contest',
        nargs='+',
        type=str,
        help="""Run a contest with the specified AI type (random, tactical). Format : --contest <game_path> <AI type> <AI options> 
                | --contest <game_path> == --contest <game_path> tactical '{difficulty:2}'
                ||| 
                random: {} (no options) | 
                tactical: {difficulty:int[0-3]} 
                ||| ex: --contest game_path tactical '{difficulty:2}'"""

    )

    def parse_ai_modes(ai_modes : list[str]) -> list[list[AiType, dict[str, any], int]]:
        parsed_modes = []
        for i in range(0, len(ai_modes), 2):
            mode = ai_modes[i]

            if ai_mapping.get(mode) is None:
                print("Error: Invalid AI mode " + mode + ".")
                exit(1)

            mode = ai_mapping[mode]


            if i + 1 >= len(ai_modes):
                print("Error: Missing options for AI mode.")
                exit(1)
            if ai_modes[i + 1][0] != '{' or ai_modes[i + 1][-1] != '}':
                print("Error: Invalid options for AI mode " + mode + ".")
                exit(1)

            # add double quotes to the keys, if there are ':' in the value
            if ":" in ai_modes[i + 1]:
                ai_modes[i + 1] = ai_modes[i +
                                           1].replace("{", "{\"").replace(":", "\":").replace(",", ",\"")
                # remove all the spaces at the beginning of the keys
                ai_modes[i + 1] = " ".join(ai_modes[i + 1].split())
                ai_modes[i + 1] = ai_modes[i + 1].replace("\" ", "\"")

            try:
                options = json.loads(ai_modes[i + 1])
            except:
                print("Error: Invalid options for AI mode " + str(mode))
                exit(1)

            parsed_modes.append([mode, options, 5000])

        return parsed_modes

    # Parse the arguments
    args = parser.parse_args()

    if args.debug:
        print('[debug]', args)

    global_settings = GlobalSettings(args.verbose, args.debug)

    if args.gui:
        return global_settings, None, None

    # Game mode mapping
    game_mode_map = {
        'classic': GameModeType.CLASSIC,
        'super': GameModeType.SUPER
    }

    # AI mapping
    ai_mapping = {
        'random': AiType.RANDOM,
        'tactical': AiType.TACTICAL
    }

    ### Contest mode

    if args.contest:

        if len(args.contest) != 1 and len(args.contest) != 3:
            print("Error: Invalid number of arguments for contest mode.", file=sys.stderr)
            print("""Format : --contest <game_path> <AI type> <AI options> 
                | --contest <game_path> == --contest <game_path> tactical '{difficulty:2}'
                ||| 
                random: {} (no options) | 
                tactical: {difficulty:int[0-2]} 
                ||| ex: --contest game_path tactical '{difficulty:2}'""", file=sys.stderr)
            exit(1)

        game_path = ""
        ai_mode = [[AiType.TACTICAL, {'difficulty': 2}, 5000]]
        if len(args.contest) >= 1:
            game_path = args.contest[0]
            # check existence of the file
            if not os.path.exists(game_path):
                print("Error: Game path does not exist.", file=sys.stderr)
                exit(1)

        if len(args.contest) > 1:
            ai_mode = parse_ai_modes(args.contest[1:])

        # add reflexion time to the ai_modes
        if args.ai_time:
            if len(args.ai_time) > 0:
                ai_mode[0][2] = args.ai_time[0]

        #convert to list of tuple
        ai_mode = [(ai_mode[i][0], ai_mode[i][1], ai_mode[i][2]) for i in range(len(ai_mode))]

        return global_settings, None, Contest(game_path, ai_mode[0])


    game_mode = None
    if args.game_mode:
        try:
            game_mode = game_mode_map[args.game_mode]
        except KeyError:
            print("Error: Invalid game mode.", file=sys.stderr)
            exit(1)

    # Blitz mode
    if args.blitz_time and not args.blitz:
        print("Warning: The --time option is ignored without --blitz", file=sys.stderr)

    # [int(a) for a in args.ai] if 'A' not in args.ai else [1, 2, 3, 4]

    # AI handling

    player_ai = []
    if args.ai:
        if args.ai == ['A'] :
            player_ai = [1, 2, 3, 4]
        else:
            try:
                player_ai = [int(a) for a in args.ai]
            except:
                print("Error: Invalid AI player number.", file=sys.stderr)
                sys.exit(1)
    else:
        player_ai = None

    # Advanced AI modes
    ai_modes = []
    if args.ai_modes:
        try:
            ai_modes = parse_ai_modes(args.ai_modes)
        except Exception as e:
            print("Error: Invalid AI modes.", file=sys.stderr)
            sys.exit(1)
    else:
        ai_modes = None

    # add reflexion time to the ai_modes
    if args.ai_time:
        for i in range(len(args.ai_time)):

            if args.ai_time[i] < 1:
                print("Error: Invalid AI reflexion time > 1 milliseconds", file=sys.stderr)
                sys.exit(1)

            ai_modes[i][2] = args.ai_time[i]

    # convert to list of tuple
    if ai_modes:
        ai_modes = [(ai_modes[i][0], ai_modes[i][1], ai_modes[i][2]) for i in range(len(ai_modes))]

    # Final validation
    if args.players and (args.players < 1 or args.players > 4):
        print("Invalid number of players (1-4)", file=sys.stderr)
        sys.exit(1)

    default = get_default()

    game_language = args.language or default['game_language']
    game_path = args.filename or default['game_path']
    game_mode = game_mode_map[args.game_mode] if args.game_mode else game_mode_map[default['game_mode']]
    dictionary_path = args.dictionary or default['dictionary_path']
    nb_players = args.players or default['nb_player']
    if nb_players < 1:
        print("Invalid number of players, must be at least 1", file=sys.stderr)
        sys.exit(1)
    player_names = args.players_names or default['player_names']
    blitz = args.blitz or default['blitz']
    blitz_time = args.blitz_time or default['blitz_time']
    for bt in blitz_time:
        if bt < 1:
            print("Invalid blitz time, must be at least 1", file=sys.stderr)
            sys.exit(1)
    player_ai = player_ai or default['player_ai']
    for id in player_ai:
        if id < 1 or id > 4:
            print("Invalid player AI, must be between 1 and 4", file=sys.stderr)
            sys.exit(1)
    ai_modes = ai_modes or default['ai_modes']
    if not (len(player_ai) == len(ai_modes)):
        print("You need to specify the same number of AI modes and options as players", file=sys.stderr)
        print(player_ai, ai_modes, file=sys.stderr)
        sys.exit(1)

    if game_path:
        # check existence of the file
        if not os.path.exists(game_path):
            print("Error: Game path does not exist.", file=sys.stderr)
            exit(1)

    start_game = StartGame(
        game_language=game_language,
        game_path=game_path,
        game_mode=game_mode,
        dictionary_path=dictionary_path,
        nb_players=nb_players,
        player_names=player_names,
        blitz=blitz,
        blitz_time=blitz_time,
        player_ai=player_ai,
        ai_modes=ai_modes,
    )

    return global_settings, start_game, None
