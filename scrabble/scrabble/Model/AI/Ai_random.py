
from scrabble.Model.AI.Ai import Ai
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Game import Game


class RandomAI(Ai):

    """
    Random AI class that randomly selects a move from the available moves.
    """


    def get_name(self) -> str:
        """
        Returns the name of the AI.
        """
        return "RandomAI"

    def get_action(self, game: Game) -> Action:
        """
        Returns a random action (WordPlacement).
        """
        #todo, new now PASS, wait SearchWord

        action = Action(ActionType.PASS, None)

        return action