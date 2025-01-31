from scrabble.utils import printDebug, printVerbose

class ControllerException:

    """This class represents an exception that can be sent by a controller. For now simply contains a message.

    :param message: The message of the exception.
    :type message: str
    """

    def __init__(self, message: str):
        self.message = message

        printDebug("ControllerException created: " + str(self))

    def get_message(self) -> str:
        """This method returns the message of the exception.

        :return: The message of the exception
        :rtype: str
        """
        return self.message

    def __str__(self):
        return "ControllerException(" + str(self.message) + ")"