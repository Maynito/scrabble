
class ControllerException:

    """This class represents an exception that can be sent by a controller. For now simply contains a message.

    :param message: The message of the exception.
    :type message: str
    """

    def __init__(self, message: str):
        assert isinstance(message, str), "message must be a str"
        self._message = message


    def get_message(self) -> str:
        """This method returns the message of the exception.

        :return: The message of the exception
        :rtype: str
        """
        return self._message

    def __str__(self):
        return "ControllerException(" + str(self._message) + ")"