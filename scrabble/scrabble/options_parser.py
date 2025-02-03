"""This module is responsible for parsing the command line options for the Scrabble game."""
import json

import scrabble
import argparse
import sys
import scrabble.i18n as i18n

options = None

# Define the printDebug and printVerbose functions (for not circular import)
printDebug = lambda message: print("DEBUG: " + message) if getOption('debug') else None
printVerbose = lambda message: print(message) if getOption('verbose') else None


def optionsDefault():
    """This try to read the file .scrabblerc in the home directory to get the default options.
        :return: None
    """
    assert False, "Not implemented yet"


def optionsParser():
    """This function parses the command line options for the Scrabble game.
        :return: None

    """

    global options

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
        '-t', '--time',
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
        '-l', '--language',
        choices=i18n.LANGUAGES,
        default='en',
        help="Specify the game language (default: en)."
    )
    parser.add_argument(
        '-ll', '--list-languages',
        action='store_true',
        help="List supported languages."
    )
    parser.add_argument(
        '-s', '--super',
        action='store_true',
        help="Play in Super Scrabble mode with a 21x21 board."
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
        (ex : --ai-modes random \'{}\' Monte-Carlo \'{depth:5,time:10}\').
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

            #add double quotes to the keys, if there are ':' in the value
            if ":" in ai_modes[i + 1]:
                ai_modes[i + 1] = ai_modes[i + 1].replace("{", "{\"").replace(":", "\":").replace(",", ",\"")
                #remove all the spaces at the beginning of the keys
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
    options = parser.parse_args()

    # Check options and display error messages if necessary
    if options.time and not options.blitz:
        print("Warning: The --time option is ignored without the --blitz option.", file=sys.stderr)

    if options.list_languages:
        print("Supported languages:", ", ".join(i18n.LANGUAGES))
        exit(0)

    if options.language:
        i18n.change_language(options.language)
        printVerbose(f"Language set to: {options.language}")

    if options.verbose:
        printVerbose("Verbose mode enabled.")

    if options.debug:
        printDebug("Debug mode enabled.")

    # Display selected options (for debugging)
    printDebug(f"Selected options: {options}")

    # Program logic
    if options.filename:
        printVerbose(f"Loading game from file: {options.filename}")
    else:
        printVerbose("Starting a new game.")

    if options.blitz:
        printVerbose(f"Blitz mode enabled with a time limit of {options.time} seconds per player.")

    if options.players:
        printVerbose(f"Number of players: {options.players}")

    if options.players_names:
        if not len(options.players_names) == options.players:
            print("Number of players names must match the number of players.")
            exit(1)
        printVerbose(f"Players names: {options.players_names}")

    if options.language:
        printVerbose(f"Game language: {options.language}")

    if options.super:
        printVerbose("Super Scrabble mode enabled.")

    if options.dictionary:
        printVerbose(f"Custom dictionary: {options.dictionary}")

    if options.gui:
        printVerbose("Graphical interface enabled.")

    if options.ai:
        if not len(options.ai) <= options.players:
            print("Number of AI players must be less or equal to the number of players.")
            exit(1)

        printVerbose(f"AI mode enabled for player: {options.ai}")

    if options.ai_modes:
        if options.ai is None:
            print("No AI mode specified.")
            exit(1)

        options.ai_modes = parse_ai_modes(options.ai_modes)

        if not (len(options.ai) == len(options.ai_modes)) :
            print("Number of AI modes must match the number of players.")
            exit(1)

        printVerbose(f"AI modes and options: {options.ai_modes}")


    # Return the options
    return options







def getOption(name: str):
    """This function returns the value of the option with the given name.

    optionsParser() must be called before calling this function.

    :param name: The name of the option
    :type name: str
    :return: The value of the option
    :rtype: any
    :raises: AttributeError: If the option does not exist

    """
    #assert options, "The options must be parsed first"
    if options is None:
        return None
    return getattr(options, name)
