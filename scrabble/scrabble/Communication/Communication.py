from queue import Queue
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Response.Response import Response
from scrabble.services.Logger import Logger


class Communication:
    """This class represents the communication between the view and the controller.

    :param logger: The logger to use
    :type logger: Logger"""

    def __init__(self, logger: Logger):
        self.request_queue = Queue()
        self.response_queue = Queue()
        self.logger = logger

    def send_request(self, request: Request, block=True):
        """This method sends a request to the controller.

        :param request: The request to send
        :type request: Request
        :param block: If the method should block until the request is sent (default is True)
        :type block: bool
        """
        self.request_queue.put(request, block=block)

        self.logger.debug("Request sent: " + str(request))

    def receive_request(self, block=True) -> Request:
        """This method receives a request from the view.

        :param block: If the method should block until a request is received (default is True)
        :type block: bool
        :return: The request received
        :rtype: Request
        """
        request = self.request_queue.get(block=block)

        self.logger.debug("Request received: " + str(request))

        return request

    def send_response(self, response: Response, block=True):
        """This method sends a response to the view.

        :param response: The response to send
        :type response: Response
        :param block: If the method should block until the response is sent (default is True)
        :type block: bool
        """
        self.response_queue.put(response, block=block)

        self.logger.debug("Response sent: " + str(response))

    def receive_response(self, block=True) -> Response:
        """This method receives a response from the controller.

        :param block: If the method should block until a response is received (default is True)
        :type block: bool
        :return: The response received
        :rtype: Response
        """
        response = self.response_queue.get(block=block)

        self.logger.debug("Response received: " + str(response))

        return response

    def __str__(self):
        return "Communication(" + str(list(self.request_queue.queue)) + ", " + str(list(self.response_queue.queue)) + ")"
