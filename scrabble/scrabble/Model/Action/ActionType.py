from enum import Enum


class ActionType(Enum):
    WORD_PLACEMENT = 1
    TRADE_LETTERS = 2
    PASS = 3
    SURRENDER = 4
    TIMEOUT = 5
    END_GAME = 6

