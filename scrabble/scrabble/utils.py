"""This module is responsible some utility functions for the Scrabble game."""

from options_parser import getOption

__all__ = ['printDebug', 'printVerbose']

def printDebug(message: str):
    """This function prints a debug message. (if the debug option is set)

    :param message: The message to print
    :type message: str
    :return: None

    """
    assert type(message) == str, "The message must be a string"
    if getOption('debug'):
        print("DEBUG: " + message)


def printVerbose(message: str):
    """This function prints a verbose message. (if the verbose option or debug option is set)

    :param message: The message to print
    :type message: str
    :return: None

    """
    assert type(message) == str, "The message must be a string"
    if getOption('verbose') or getOption('debug'):
        print(message)
