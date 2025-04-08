from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Action.WordPlacement import WordPlacement


class Action:
    """This class represents an action that can be performed during a game of Scrabble.

    :param action_type: The type of action.
    :type action_type: ActionType
    :param action_data: The data associated with the action.
    :type action_data: WordPlacement | TradeLetters | None
    """

    def __init__(self, action_type: ActionType, action_data: WordPlacement | TradeLetters | None = None):

        assert isinstance(
            action_type, ActionType), "action_type must be an ActionType"
        assert isinstance(action_data, WordPlacement) or isinstance(action_data, TradeLetters) or action_data is None, (
            "action_data must be a WordPlacement, TradeLetters or None")

        self._action_type = action_type
        self._action_data = action_data

        if action_type == ActionType.WORD_PLACEMENT:
            assert isinstance(action_data, WordPlacement)
        elif action_type == ActionType.TRADE_LETTERS:
            assert isinstance(action_data, TradeLetters)
        else:
            assert action_data is None

    def get_action_type(self) -> ActionType:
        """This method returns the type of action.

        :return: The type of action
        :rtype: ActionType
        """
        return self._action_type

    def get_action_data(self) -> WordPlacement | TradeLetters | None:
        """This method returns the data associated with the action.

        :return: The data associated with the action
        :rtype: WordPlacement | TradeLetters | None
        """
        return self._action_data

    def __str__(self):
        return "Action(" + str(self._action_type.name) + ", " + str(self._action_data) + ")"

    def __eq__(self, other):
        if not isinstance(other, Action):
            return False
        return self._action_type == other.get_action_type() and self._action_data == other.get_action_data()

    def __ne__(self, other):
        return not self.__eq__(other)
