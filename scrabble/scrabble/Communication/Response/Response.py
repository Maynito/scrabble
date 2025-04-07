from scrabble.Communication.Response.ContollerSuccess import ControllerSuccess
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Model.Game import Game


class Response:
    """This class represents a response that can be sent by a controller. It contains a type and a data field.

    :param response_type: The type of the response.
    :type response_type: ResponseType
    :param response: The data of the response.
    :type response: Game | ControllerException | ControllerSuccess | None
    """

    def __init__(self, response_type: ResponseType, response: Game | ControllerException | ControllerSuccess | None):
        assert isinstance(
            response_type, ResponseType), "response_type must be a ResponseType"

        if response_type == ResponseType.GAME:
            assert isinstance(
                response, Game), "response must be a Game, for " + str(response_type.name)
        elif response_type == ResponseType.CONTROLLER_EXCEPTION:
            assert isinstance(
                response, ControllerException), "response must be a ControllerException, for " + str(response_type.name)
        elif response_type == ResponseType.CONTROLLER_SUCCESS:
            assert isinstance(
                response, ControllerSuccess), "response must be a ControllerSuccess, for " + str(response_type.name)
        else:
            assert response is None, "response must be None, for " + \
                                     str(response_type.name)

        self._response_type = response_type
        self._response = response

    def get_type(self) -> ResponseType:
        """This method returns the type of the response.

        :return: The type of the response
        :rtype: ResponseType
        """
        return self._response_type

    def get_response(self) -> Game | ControllerException | ControllerSuccess | None:
        """This method returns the data of the response.

        :return: The data of the response
        :rtype: Game | ControllerException | ControllerSuccess | None
        """
        return self._response

    def __str__(self):
        return "Response(" + str(self._response_type.name) + ", " + str(self._response) + ")"
