from enum import Enum


class ResponseType(Enum):
    PING = 0
    GAME = 1
    CONTROLLER_EXCEPTION = 2
    CONTROLLER_SUCCESS = 3
