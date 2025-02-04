"""This module is responsible for parsing the command line options for the Scrabble game."""
import json

import scrabble
import argparse
import sys
from scrabble.services.GlobalSettings import GlobalSettings
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Communication.Request.StartGame import StartGame


def parse_and_get_sl_sg() -> (GlobalSettings, StartGame):
    """This function parses the command line options and returns the global settings and the game settings.

    :return: The global settings and the game settings
    :rtype: (GlobalSettings, StartGame)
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
        '-b', '--blitz',
        action='store_true',
        help="Play in blitz mode with a time limit per player."
    )
    parser.add_argument(
        '-bt', '--blitz-time',
        nargs='?',
        type=int,
        const=1800,
        help="Specify the time limit in seconds for each player in blitz mode (default: 1800 (30 minutes)."
    )
    parser.add_argument(
        '-p', '--players',
        type=int,
        choices=[1, 2, 3, 4],
        default=2,
        help="Specify the number of players for a game (1 to 4, default: 2)."
    )
    parser.add_argument(
        '-pn', '--players-names',
        nargs='+',
        type=str,
        help="Specify the names of the players."
    )
    parser.add_argument(
        '-gm', '--game_mode',
        type=str,
        choices=['classic', 'super'],
        default='classic',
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
        nargs='?',
        type=bool,
        const=False,
        help="Launch the graphical interface."
    )
    parser.add_argument(
        '--ai-modes',
        nargs='+',
        type=str,
        help="""Specify AI modes and options. Format: mode_name options
        random: {} (no options)
        Monte-Carlo: {depth:int, time:int}
        (ex : --ai-modes random '{}' Monte-Carlo '{depth:5,time:10}').
        """
    )

    def parse_ai_modes(ai_modes):
        parsed_modes = {}
        for i in range(0, len(ai_modes), 2):
            mode = ai_modes[i]
            if i + 1 >= len(ai_modes):
                print("Error: Missing options for AI mode.")
                exit(1)
            if ai_modes[i + 1][0] != '{' or ai_modes[i + 1][-1] != '}':
                print("Error: Invalid options for AI mode " + mode + ".")
                exit(1)

            # add double quotes to the keys, if there are ':' in the value
            if ":" in ai_modes[i + 1]:
                ai_modes[i + 1] = ai_modes[i + 1].replace("{", "{\"").replace(":", "\":").replace(",", ",\"")
                # remove all the spaces at the beginning of the keys
                ai_modes[i + 1] = " ".join(ai_modes[i + 1].split())
                ai_modes[i + 1] = ai_modes[i + 1].replace("\" ", "\"")

            try:
                options = json.loads(ai_modes[i + 1])
            except json.JSONDecodeError as e:
                print("Error: Invalid options for AI mode " + mode + ".")
                exit(1)

            parsed_modes[mode] = options

        return parsed_modes

    # Parse the arguments
    args = parser.parse_args()

    global_settings = GlobalSettings(args.verbose, args.debug)

    if args.gui:
        return global_settings, None

    # Game mode
    game_mode_map = {
        'classic': GameModeType.CLASSIC,
        'super': GameModeType.SUPER
    }

    game_mode = None
    try:
        game_mode = game_mode_map[args.game_mode]
    except KeyError:
        print("Error: Invalid game mode.", file=sys.stderr)

    # Blitz mode
    if args.blitz_time and not args.blitz:
        print("Warning: The --time option is ignored without --blitz", file=sys.stderr)

    # [int(a) for a in args.ai] if 'A' not in args.ai else [1, 2, 3, 4]

    # AI handling
    ai_mapping = {
        'random': AiType.RANDOM,
    }

    player_ai = []
    if args.ai:
        player_ai = [int(a) for a in args.ai] if 'A' not in args.ai else [1, 2, 3, 4]

    # Advanced AI modes
    ai_modes = []
    ai_options = []
    if args.ai_modes:
        try:
            parsed_ai_modes = parse_ai_modes(args.ai_modes)
            for mode, options in parsed_ai_modes.items():
                ai_modes.append(ai_mapping[mode])
                ai_options.append(options)
        except Exception as e:
            print("Error: Invalid AI modes.", file=sys.stderr)
            sys.exit(1)

    # Final validation
    if args.players < 1 or args.players > 4:
        print("Invalid number of players (1-4)", file=sys.stderr)
        sys.exit(1)

    start_game = StartGame(
        game_path=args.filename,
        nb_players=args.players,
        player_names=args.players_names or [],
        blitz=args.blitz or False,
        blitz_time=args.blitz_time or 1800,
        game_mode=game_mode,
        dictionary_path=args.dictionary,
        player_ai=player_ai,
        ai_modes=ai_modes,
        ai_options=ai_options
    )

    return global_settings, start_game
