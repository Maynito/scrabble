from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Request.Contest import Contest
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.Action.Action import Action


class Request:
    """This class represents a request that can be sent by a view. It contains a type and a data field.

    :param request_type: The type of the response.
    :type request_type: ResponseType
    :param request: The data of the response.
    :type request: Action | StartGame | Save | Load | ChangeName | Contest None
    """

    def __init__(self, request_type: RequestType, request: Action | StartGame | Save | Load | ChangeName | Contest | None):
        assert isinstance(
            request_type, RequestType), "request_type must be a RequestType"

        if request_type == RequestType.ACTION:
            assert isinstance(request, Action), "request must be an Action"
        elif request_type == RequestType.START_GAME:
            assert isinstance(request, StartGame), "request must be a StartGame"
        elif request_type == RequestType.SAVE:
            assert isinstance(request, Save), "request must be a Save"
        elif request_type == RequestType.LOAD:
            assert isinstance(request, Load), "request must be a Load"
        elif request_type == RequestType.CHANGE_NAME:
            assert isinstance(request, ChangeName), "request must be a ChangeName"
        elif request_type == RequestType.CONTEST:
            assert isinstance(request, Contest), "request must be a Contest"
        else:
            assert request is None, "request must be None"

        self._request_type = request_type
        self._request = request

    def get_type(self) -> RequestType:
        """This method returns the type of the request.

        :return: The type of the request
        :rtype: RequestType
        """
        return self._request_type

    def get_request(self) -> Action | StartGame | Save | Load | ChangeName | Contest | None:
        """This method returns the data of the request.

        :return: The data of the request
        :rtype: Action | StartGame | Save | Load | ChangeName | Contest | None
        """
        return self._request

    def __str__(self):
        return "Request(" + str(self._request_type.name) + ", " + str(self._request) + ")"
