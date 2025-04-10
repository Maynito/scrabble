from enum import Enum


class RequestType(Enum):
    PING = 0
    GAME = 1
    ACTION = 2
    START_GAME = 3
    QUIT = 4
    SAVE = 5
    LOAD = 6
    CHANGE_NAME = 7
    UNDO = 8
    REDO = 9
    FINISH = 10
    CONTEST = 11
