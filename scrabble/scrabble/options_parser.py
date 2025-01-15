"""This module is responsible for parsing the command line options for the Scrabble game."""

import scrabble
import argparse
import sys
import i18n

options = None

# Define the printDebug and printVerbose functions (for not circular import)
printDebug = lambda message: print("DEBUG: " + message) if getOption('debug') else None
printVerbose = lambda message: print(message) if getOption('verbose') or getOption('debug') else None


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
        epilog="Usage example: scrabble -p 3 -l fr -b -t 20"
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
        const=30,
        help="Specify the time limit in minutes for each player in blitz mode (default: 30)."
    )
    parser.add_argument(
        '-p', '--players',
        type=int,
        choices=[2, 3, 4],
        default=2,
        help="Specify the number of players for a game (2 to 4, default: 2)."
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
        '-c', '--contest',
        type=str,
        help="Run the program in contest mode by loading a game from a file."
    )
    parser.add_argument(
        '-a', '--ai',
        nargs='?',
        type=str,
        choices=['1', '2', '3', '4', 'A'],
        const='2',
        help="Run the program in AI mode for the specified player (1, 2, 3, 4, A for all, default: 2 if no argument is provided)."
    )
    parser.add_argument(
        '-g', '--gui',
        action='store_true',
        help="Launch the graphical interface."
    )
    parser.add_argument(
        '--ai-mode',
        choices=['minimax', 'mcts'],
        help="Specify the AI mode (minimax or mcts)."
    )
    parser.add_argument(
        '--ai-depth',
        type=int,
        help="Specify the search depth for the AI algorithm."
    )
    parser.add_argument(
        '--ai-time',
        nargs='?',
        type=int,
        const=5,
        help="Specify the reflection time for the AI algorithm in seconds (default: 5)."
    )

    # Parse the arguments
    options = parser.parse_args()

    # Check options and display error messages if necessary
    if options.time and not options.blitz:
        print("Warning: The --time option is ignored without the --blitz option.", file=sys.stderr)

    if options.list_languages:
        print("Supported languages: en, fr")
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
        printVerbose(f"Blitz mode enabled with a time limit of {options.time} minutes per player.")

    if options.players:
        printVerbose(f"Number of players: {options.players}")

    if options.language:
        printVerbose(f"Game language: {options.language}")

    if options.super:
        printVerbose("Super Scrabble mode enabled.")

    if options.dictionary:
        printVerbose(f"Custom dictionary: {options.dictionary}")

    if options.contest:
        printVerbose(f"Contest mode enabled with file: {options.contest}")

    if options.ai:
        printVerbose(f"AI mode enabled for player: {options.ai}")

    if options.gui:
        printVerbose("Graphical interface enabled.")

    if options.ai_mode:
        printVerbose(f"AI mode: {options.ai_mode}")

    if options.ai_depth:
        printVerbose(f"AI search depth: {options.ai_depth}")

    if options.ai_time:
        printVerbose(f"AI reflection time: {options.ai_time} seconds")




def getOption(name: str):
    """This function returns the value of the option with the given name.

    optionsParser() must be called before calling this function.

    :param name: The name of the option
    :type name: str
    :return: The value of the option
    :rtype: any
    :raises: AttributeError: If the option does not exist

    """
    assert options, "The options must be parsed first"
    return getattr(options, name)
