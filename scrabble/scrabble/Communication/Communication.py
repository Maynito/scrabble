from queue import Queue

from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Response.Response import Response
from scrabble.services.Logger import Logger


class Communication:
    """This class represents the communication between the view and the controller.

    :param logger: The logger to use
    :type logger: Logger
    """

    def __init__(self, logger: Logger):
        assert isinstance(logger, Logger), "logger must be a Logger"
        self._request_queue = Queue()
        self._response_queue = Queue()
        self._logger = logger

    def send_request(self, request: Request, block: bool = True):
        """This method sends a request to the controller.

        :param request: The request to send
        :type request: Request
        :param block: If the method should block until the request is sent (default is True)
        :type block: bool
        """
        assert isinstance(request, Request), "request must be a Request"
        assert isinstance(block, bool), "block must be a bool"

        self._request_queue.put(request, block=block)

        self._logger.debug("Request sent: " + str(request))

    def receive_request(self, block: bool = True) -> Request:
        """This method receives a request from the view.

        :param block: If the method should block until a request is received (default is True)
        :type block: bool
        :return: The request received
        :rtype: Request
        """
        assert isinstance(block, bool), "block must be a bool"

        request = self._request_queue.get(block=block)

        self._logger.debug("Request received: " + str(request))

        return request

    def send_response(self, response: Response, block: bool = True):
        """This method sends a response to the view.

        :param response: The response to send
        :type response: Response
        :param block: If the method should block until the response is sent (default is True)
        :type block: bool
        """
        assert isinstance(response, Response), "response must be a Response"
        assert isinstance(block, bool), "block must be a bool"

        self._response_queue.put(response, block=block)

        self._logger.debug("Response sent: " + str(response))

    def receive_response(self, block: bool = True) -> Response:
        """This method receives a response from the controller.

        :param block: If the method should block until a response is received (default is True)
        :type block: bool
        :return: The response received
        :rtype: Response
        """
        assert isinstance(block, bool), "block must be a bool"

        response = self._response_queue.get(block=block)

        self._logger.debug("Response received: " + str(response))

        return response

    def __str__(self):
        return "Communication(" + str(list(self._request_queue.queue)) + ", " + str(
            list(self._response_queue.queue)) + ")"
