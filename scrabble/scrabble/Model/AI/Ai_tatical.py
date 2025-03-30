
from scrabble.Model.AI.Ai import Ai
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Game import Game
from scrabble.Model.AI.SearchWord import SearchWord
from scrabble.Model.GameMode.GameModeType import GameModeType


class TacticalAI(Ai):

    """
    Tactical AI class, find the best action to play.

    :param ai_options: AI options (optional) default {difficulty: 1})
    :type ai_options: dict[str, any]
    :param game_mode: Game mode (NORMAL or TACTICAL)
    :type game_mode: GameMode
    :raises ValueError: If game mode is not NORMAL or TACTICAL

    """

    def __init__(self, ai_options: dict[str, any], game_mode : 'GameMode'):
        self._searchWord = None
        self._gameMode = game_mode

        if not game_mode.get_type() in [GameModeType.CLASSIC, GameModeType.SUPER]:
            raise ValueError("Game mode must be CLASSIC or SUPER")

        if len(ai_options.keys()) == 0:
            ai_options = {"difficulty": 1}

        if not isinstance(ai_options, dict):
            raise ValueError("ai_options must be a dict")
        if "difficulty" not in ai_options:
            raise ValueError("ai_options must contain difficulty")

        if not isinstance(ai_options["difficulty"], int):
            raise ValueError("ai_options difficulty must be an int")

        if ai_options["difficulty"] < 0 or ai_options["difficulty"] > 2:
            raise ValueError("ai_options difficulty must be between 0 and 2")

        self.difficulty = ai_options["difficulty"]




    def get_name(self) -> str:
        """
        Returns the name of the AI.
        """
        return "TacticalAI"

    def get_action(self, game: Game) -> Action:
        """
        Returns the AI action.
        """
        if self._searchWord is None:
            self._searchWord = SearchWord(game.get_dictionary().get_dict())

        possible_word_placement = self._searchWord.find_possible_words(game.get_current_player().get_rack(), game.get_board())

        true_word_placement = []
        for word_placement in possible_word_placement:
            is_valid, score = self._gameMode.get_score(game.get_copy(), Action(ActionType.WORD_PLACEMENT, word_placement))
            if is_valid:
                true_word_placement.append((word_placement, score))

        # sort
        true_word_placement.sort(key=lambda x: x[1], reverse=True)

        # if no word placement is possible, return a pass action
        if len(true_word_placement) == 0:
            return Action(ActionType.PASS)

        return Action(ActionType.WORD_PLACEMENT, true_word_placement[0][0])