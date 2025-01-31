from scrabble.utils import printDebug, printVerbose
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Model.Action.Action import Action
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Model.Game import Game



class Request:

    """This class represents a request that can be sent by a view. It contains a type and a data field.

    :param request_type: The type of the response.
    :type request_type: ResponseType
    :param request: The data of the response.
    :type request: Action | StartGame | Save | Load | ChangeName | Game | None
    """

    def __init__(self, request_type: RequestType, request: Action | StartGame | Save | Load | ChangeName | Game | None):
        self.request_type = request_type
        self.request = request

        printDebug("Request created: " + str(self))

    def get_type(self) -> RequestType:
        """This method returns the type of the request.

        :return: The type of the request
        :rtype: RequestType
        """
        return self.request_type

    def get_request(self) -> Action | StartGame | Save | Load | ChangeName | Game | None:
        """This method returns the data of the request.

        :return: The data of the request
        :rtype: Action | StartGame | Save | Load | ChangeName | Game | None
        """
        return self.request

    def __str__(self):
        return "Request(" + str(self.request_type.name) + ", " + str(self.request) + ")"
