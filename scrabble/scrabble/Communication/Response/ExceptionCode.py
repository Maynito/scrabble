from enum import Enum


class ExceptionCode(Enum):
    CRITICAL_ERROR = -1
    TIME_OUT = 0
    INVALID_ACTION = 1
    INVALID_NAME = 2
    INVALID_ID = 3

    #WordPlacement
    INVALID_WORDS = 100
    INVALID_POSITION = 101

    LETTER_NOT_IN_RACK = 102 # also TradeLetter

    #TradeLetter
    BAG_TOO_SMALL = 200

    #History
    UNDO_NOT_POSSIBLE = 300
    REDO_NOT_POSSIBLE = 301

    #ChangeName
    NAME_ALREADY_USED = 401
    NAME_TOO_LONG = 402

    #SAVE
    SAVE_ERROR = 500

    #LOAD
    LOAD_ERROR = 600

    #Initialization
    DICTIONARY_NOT_FOUND = 700
    INVALID_NUMBER_OF_PLAYERS = 701
    INVALID_LANGUAGE = 702