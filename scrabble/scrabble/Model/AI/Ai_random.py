import random

from scrabble.Model.AI.Ai import Ai
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.AI.SearchWord import SearchWord
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Game import Game
from scrabble.Model.GameMode.GameModeType import GameModeType


class RandomAI(Ai):
    """
    Random AI class that randomly selects a move from the available moves.
    """

    def __init__(self, ai_options: dict[str, any], game_mode: 'GameMode', max_reflexion_time: int = 5000):

        super().__init__(max_reflexion_time)

        self._searchWord = None
        self._gameMode = game_mode
        self._options = {}

        if not game_mode.get_type() in [GameModeType.CLASSIC, GameModeType.SUPER]:
            raise ValueError("Game mode must be CLASSIC or SUPER")

        if not isinstance(ai_options, dict):
            raise ValueError("ai_options must be a dict")

    def get_name(self) -> str:
        """
        Returns the name of the AI.
        """
        return "RandomAI"

    def get_options(self) -> dict[str, any]:
        """
        Returns the difficulty of the AI.
        """
        return self._options

    def get_type(self) -> AiType:
        """
        Returns the type of the AI.
        """
        return AiType.RANDOM

    def get_action(self, game: Game) -> Action:
        """
        Returns a random action (WordPlacement).

        :param game: The game
        :type game: Game
        :return: The move to play
        :rtype: Action
        """

        if self._searchWord is None:
            self._searchWord = SearchWord(game.get_dictionary().get_dict())

        possible_word_placement = self._searchWord.find_possible_words(game.get_current_player().get_rack(),
                                                                       game.get_board())

        true_word_placement = []
        for word_placement in possible_word_placement:
            is_valid, score = self._gameMode.get_score(game,
                                                       Action(ActionType.WORD_PLACEMENT, word_placement))
            if is_valid:
                true_word_placement.append((word_placement, score))

        # if no word placement is possible, return a pass action
        if len(true_word_placement) == 0:
            if len(game.get_bag().get_letters()) < 7:
                return Action(ActionType.PASS)
            trade_letters = TradeLetters(
                game.get_current_player().get_rack().get_letters())
            return Action(ActionType.TRADE_LETTERS, trade_letters)

        random_choice = random.choice(true_word_placement)[0]

        return Action(ActionType.WORD_PLACEMENT, random_choice)
