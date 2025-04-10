from scrabble.Communication.Response.SuccessCode import SuccessCode
from scrabble.Model.Action.Action import Action


class ControllerSuccess:
    """
    This class represents a success response that can be sent by a controller. It contains a success code and a data field.

    :param success_code: The success code of the response.
    :type success_code: SuccessCode
    :param data: The data of the response. (default: None)
    :type data: any

    DOCUMENTATION OF DATA

    success_code -> data

    SuccessCode.CONTEST -> Action (the action given by the AI)

    all other success codes -> None
    """

    def __init__(self, success_code: SuccessCode, data: any = None):
        self._success_code = success_code
        self._data = data

        if self._success_code == SuccessCode.CONTEST:
            assert isinstance(data, Action), "data must be an Action, for " + str(success_code.name)

        else:
            assert data is None, "data must be None, for " + str(success_code.name)

    def get_success_code(self) -> SuccessCode:
        """This method returns the success code of the response.

        :return: The success code of the response
        :rtype: SuccessCode
        """
        return self._success_code

    def get_data(self) -> any:
        """This method returns the data of the response.

        :return: The data of the response
        :rtype: any
        """
        return self._data

    def __str__(self):
        return "ControllerSuccess(" + str(self._success_code) + ", " + str(self._data) + ")"
