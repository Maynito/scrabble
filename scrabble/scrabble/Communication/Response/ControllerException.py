from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Model.Game import Game
from scrabble.Model.Letter import Letter


class ControllerException:

    """
    This class represents a exception response that can be sent by a controller. It contains a exception code and a data field.

    :param exception_code: The exception code of the response.
    :type exception_code: ExceptionCode
    :param data: The data of the response.
    :type data: any

    DOCUMENTATION OF DATA

    exception_code -> data

    ExceptionCode.CRITICAL_ERROR -> none
    ExceptionCode.TIME_OUT -> Game (current player changed)
    ExceptionCode.INVALID_NAME -> none
    ExceptionCode.INVALID_ACTION -> none
    ExceptionCode.INVALID_ID -> none

    ExceptionCode.INVALID_WORDS -> list(str) (invalid word)
    ExceptionCode.INVALID_POSITION -> none
    ExceptionCode.LETTER_NOT_IN_RACK -> list[Letter] (letters not in rack)

    ExceptionCode.BAG_TOO_SMALL -> none

    ExceptionCode.UNDO_NOT_POSSIBLE -> none
    ExceptionCode.REDO_NOT_POSSIBLE -> none

    ExceptionCode.NAME_ALREADY_USED -> none
    ExceptionCode.NAME_TOO_LONG -> none

    ExceptionCode.SAVE_ERROR -> none

    ExceptionCode.LOAD_ERROR -> none
    """

    def __init__(self, exception_code : ExceptionCode, data: any):
        self._exception_code = exception_code
        self._data = data

        if self._exception_code == ExceptionCode.TIME_OUT:
            assert isinstance(data, Game), "data must be a Game, for " + str(exception_code.name)
        elif self._exception_code == ExceptionCode.INVALID_WORDS:
            assert isinstance(data, list) and all(isinstance(x, str) for x in data), "data must be a list of str, for " + str(exception_code.name)
        elif self._exception_code == ExceptionCode.LETTER_NOT_IN_RACK:
            assert isinstance(data, list) and all(isinstance(x, Letter) for x in data), "data must be a list of Letter, for " + str(exception_code.name)
        else:
            assert data is None, "data must be None, for " + str(exception_code.name)


    def get_exception_code(self) -> ExceptionCode:
        """This method returns the exception code of the response.

        :return: The exception code of the response
        :rtype: ExceptionCode
        """
        return self._exception_code

    def get_data(self) -> any:
        """This method returns the data of the response.

        :return: The data of the response
        :rtype: any
        """
        return self._data


    def __str__(self):

        if self._exception_code == ExceptionCode.TIME_OUT:
            data_str = "Game"
        elif self._exception_code == ExceptionCode.INVALID_WORDS:
            data_str = str(self._data)
        elif self._exception_code == ExceptionCode.LETTER_NOT_IN_RACK:
            data_str = "[" + ", ".join(str(x) for x in self._data) + "]"
        else:
            data_str = "None"

        return "ControllerException(" + str(self._exception_code) + ", " + data_str + ")"