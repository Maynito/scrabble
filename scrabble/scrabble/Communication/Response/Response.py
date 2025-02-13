from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Model.Game import Game


class Response:

    """This class represents a response that can be sent by a controller. It contains a type and a data field.

    :param response_type: The type of the response.
    :type response_type: ResponseType
    :param response: The data of the response.
    :type response: Game | ControllerException | None
    """

    def __init__(self, response_type: ResponseType, response: Game | ControllerException | None):
        assert isinstance(response_type, ResponseType), "response_type must be a ResponseType"
        assert response is None or isinstance(response, Game) or isinstance(response, ControllerException), (
            "response must be Game | ControllerException | None"
        )
        self._response_type = response_type
        self._response = response


    def get_type(self) -> ResponseType:
        """This method returns the type of the response.

        :return: The type of the response
        :rtype: ResponseType
        """
        return self._response_type

    def get_response(self) -> Game | ControllerException | None:
        """This method returns the data of the response.

        :return: The data of the response
        :rtype: Game | ControllerException | None
        """
        return self._response

    def __str__(self):
        return "Response(" + str(self._response_type.name) + ", " + str(self._response) + ")"
