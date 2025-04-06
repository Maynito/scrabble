import random
import multiprocessing as mp
import pickle
import time
import math

from scrabble.Model.AI.Ai import Ai
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Game import Game
#from scrabble.Model.AI.SearchWord import SearchWord
#from scrabble.Model.AI.SearchWordTEST import SearchWord
from scrabble.Model.AI.SearchWordTEST_multithread import SearchWord
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.AI.AiType import AiType


def _proc_func(game_mode : 'GameMode', game: Game, sub_possible_word_placement: list[WordPlacement]) -> list[tuple[WordPlacement, int]]:
    """
    Process a chunk of possible word placements.
    """
    true_word_placement = []
    for word_placement in sub_possible_word_placement:
        is_valid, score = game_mode.get_score(game, Action(ActionType.WORD_PLACEMENT, word_placement))
        if is_valid:
            true_word_placement.append((word_placement, score))
    return true_word_placement

def _starmap_adapter(args):
    return _proc_func(*args)


class TacticalAI(Ai):

    """
    Tactical AI class, find the best action to play.

    :param ai_options: AI options (optional) default {difficulty: 1})
    :type ai_options: dict[str, any]
    :param game_mode: Game mode (NORMAL or SUPER)
    :type game_mode: GameMode
    :raises ValueError: If game mode is not NORMAL or TACTICAL

    """

    def __init__(self, ai_options: dict[str, any], game_mode : 'GameMode'):
        self._searchWord = None
        self._game_mode = game_mode
        self._options = ai_options

        if not game_mode.get_type() in [GameModeType.CLASSIC, GameModeType.SUPER]:
            raise ValueError("Game mode must be CLASSIC or SUPER")

        if len(self._options.keys()) == 0:
            self._options = {"difficulty": 1}

        if not isinstance(self._options, dict):
            raise ValueError("ai_options must be a dict")
        if "difficulty" not in self._options:
            raise ValueError("ai_options must contain difficulty")

        if not isinstance(self._options["difficulty"], int):
            raise ValueError("ai_options difficulty must be an int")

        if self._options["difficulty"] < 0 or self._options["difficulty"] > 2:
            raise ValueError("ai_options difficulty must be between 0 and 2")

        self.difficulty = self._options["difficulty"]


    def get_options(self) -> dict[str, any]:
        """
        Returns the options of the AI.

        :return: The options of the AI
        :rtype: list
        """
        return self._options


    def get_type(self) -> AiType:
        """
        Returns the type of the AI.

        :return: The type of the AI
        :rtype: str
        """
        return AiType.TACTICAL


    def get_name(self) -> str:
        """
        Returns the name of the AI.
        """
        if self.difficulty == 0:
            return "TacticalAI (easy)"

        if self.difficulty == 1:
            return "TacticalAI (normal)"

        if self.difficulty == 2:
            return "TacticalAI (hard)"

        assert False, "difficulty must be between 0 and 2"




    def get_action(self, game: Game) -> Action:
        """
        Returns the AI action.

        :param game: The game
        :type game: Game
        :return: The move to play
        :rtype: Action
        """
        if self._searchWord is None:
            self._searchWord = SearchWord(game.get_dictionary()) #.get_dict() for the normal searchword import


        start_time = time.time_ns() # User timing start

        possible_word_placement = self._searchWord.find_possible_words(game.get_current_player().get_rack(), game.get_board())
        possible_word_placement = list(possible_word_placement)

        print("DEBUG AI: find time : ", (time.time_ns() - start_time) // 1000000, "ms") # User timing print

        if not possible_word_placement: # Handle empty list before processing
             print("DEBUG AI: possible word placement: 0")
             return Action(ActionType.PASS)

        print("DEBUG AI: possible word placement: ", len(possible_word_placement))

        start_proc_time = time.time_ns() # User timing start

        true_word_placement = []
        result = [] # To store results from workers

        try:
            num_processes = mp.cpu_count()
            factor = 1
            chunk_size_for_tasks = max(1, len(possible_word_placement) // (num_processes * factor))

            # Prepare arguments for each task (each task processes a chunk via _proc_func)
            tasks_args = [
                (self._game_mode, game, possible_word_placement[i:i + chunk_size_for_tasks])
                for i in range(0, len(possible_word_placement), chunk_size_for_tasks)
            ]

            # Use imap_unordered for dynamic task distribution
            with mp.Pool(processes=num_processes) as pool:
                results_iterator = pool.imap_unordered(_starmap_adapter, tasks_args, chunksize=1)
                # Collect results as they become available
                result = [res for res in results_iterator if res] # Collect non-empty results

            # flatten the result
            for sub_result in result:
                true_word_placement.extend(sub_result)

        except Exception as e:
            # multiprocessing error
            # sequential processing
            true_word_placement = _proc_func(self._game_mode, game, possible_word_placement)


        print("DEBUG AI: proc time : ", (time.time_ns() - start_proc_time) // 1000000, "ms")

        print("DEBUG AI: true word placement: ", len(true_word_placement))


        true_word_placement.sort(key=lambda x: x[1], reverse=True)

        # if no word placement is possible, return a pass action
        if len(true_word_placement) == 0:
            return Action(ActionType.PASS)


        # dummy AI
        if self.difficulty == 0:

            pass_random = random.randint(0, 5)
            # 20% chance to pass
            if pass_random == 0:
                return Action(ActionType.PASS)

            worst_percent = max(1, len(true_word_placement) // 5)
            random_choice = random.choice(true_word_placement[-worst_percent:])
            return Action(ActionType.WORD_PLACEMENT, random_choice[0])


        # like a human player
        if self.difficulty == 1:
            median_index = len(true_word_placement) // 2

            # the first and third quartile
            q1_index = len(true_word_placement) // 4
            q3_index = (3 * len(true_word_placement)) // 4

            median_score = true_word_placement[median_index][1]

            max_score = true_word_placement[0][1]
            min_score = true_word_placement[-1][1]

            """if median_score >= (max_score + min_score) // 1.5: # if the median is too low, we chose the third quartile
                choice = true_word_placement[q3_index][0]"""
            if median_score <= (max_score + min_score) // 3: # if the median is too low, we chose the first quartile
                choice = true_word_placement[q1_index][0]
                assert true_word_placement[q1_index][1] >= true_word_placement[median_index][1]
            else:
                # if the median score is between the two, we choose the median
                choice = true_word_placement[median_index][0]

            return Action(ActionType.WORD_PLACEMENT, choice)


        # strong AI
        if self.difficulty == 2:
            return Action(ActionType.WORD_PLACEMENT, true_word_placement[0][0])

        return Action(ActionType.WORD_PLACEMENT, true_word_placement[0][0])