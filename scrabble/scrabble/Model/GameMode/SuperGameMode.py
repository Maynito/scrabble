import os

from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.AI.Ai_random import RandomAI
from scrabble.Model.AI.Ai_tactical import TacticalAI
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.Game import Game
from scrabble.Model.Board import Board
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.Player import Player
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.History import History
from scrabble.Model.Clock import Clock
from scrabble.Model.Letter import Letter
import scrabble.services.scrabble_pattern_infinite_extended as spie

class SuperGameMode(GameMode):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self, options: dict[str, any] = {}):
        """Constructor method"""
        assert isinstance(options, dict), "options must be a dictionary"
        super().__init__(options)

    def get_type(self) -> GameModeType:
        """This method returns the type of the game mode.

        :return: The type of the game mode
        :rtype: GameModeType
        """
        return GameModeType.SUPER

    def init_game(self, start_game: StartGame) -> Game | ControllerException:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game or a ControllerException if the game cannot be initialized
        :rtype: Game | ControllerException
        """
        assert isinstance(start_game, StartGame), "start_game must be a StartGame object"

        # Get the language of the game
        lang = start_game.get_game_language()

        if not lang in ['en', 'fr']:
            return ControllerException(ExceptionCode.INVALID_LANGUAGE, None)

        # Generate all the letters for the bag
        letters = self._get_letters_to_draw(lang)

        # Generate the bag of letters
        bag = BagOfLetters(letters)

        history = History()

        # Generate the players
        if start_game.get_nb_players() < 1 or start_game.get_nb_players() > 4:
            return ControllerException(ExceptionCode.INVALID_NUMBER_OF_PLAYERS, None)
        players = []

        def _is_ai(index: int) -> bool:
            return (index+1) in start_game.get_player_ai()

        ai_count = 0
        for i in range(start_game.get_nb_players()):
            _id = i
            name = ""
            ai = None

            if _is_ai(i):
                ai_modes = start_game.get_ai_modes()
                ai_mode = ai_modes[ai_count][0]
                if ai_mode == AiType.RANDOM:
                    ai = RandomAI()
                elif ai_mode == AiType.TACTICAL:
                    try:
                        ai = TacticalAI(ai_modes[ai_count][1], self)
                    except:
                        return ControllerException(ExceptionCode.AI_INVALID_PARAM, None)
                name = ai.get_name()
                ai_count += 1
            else:
                name = "Player_" + str(i) if len(start_game.get_player_names()) <= (i - ai_count) else start_game.get_player_names()[i - ai_count]

            rack = Rack(bag.draw(7))
            players.append(Player(_id, name, rack, ai=ai))

        # Generate the board

        board_str = spie.get_scrabble_board(21)

        def _get_tile_from_board_str(i, j) -> Tile:
            if board_str[i][j] == '--':
                return Tile()
            else:
                str = board_str[i][j]

                coef = str[:-1]  # remove the last character (L or W)
                # convert the string to int
                coef = int(coef)

                if str[-1] == 'L':
                    return Tile(letter_multiplier=coef)
                elif str[-1] == 'W':
                    return Tile(word_multiplier=coef)
                else:
                    assert False, "scrabble pattern infinite extended error"

        board = Board(21, 21)
        for i in range(21):
            for j in range(21):
                board.set_tile(i, j, _get_tile_from_board_str(i, j))


        # Generate the game
        try:
            dictionary = Dictionary(lang=lang, path=start_game.get_dictionary_path())
        except:
            return ControllerException(ExceptionCode.DICTIONARY_NOT_FOUND, None)

        # blitz mode
        clock = None
        if start_game.is_blitz():

            times = start_game.get_blitz_time()

            need_to_fill = len(players) - len(times) # fill default time 1800
            if need_to_fill > 0:
                times += [1800] * need_to_fill
            if need_to_fill < 0:
                times = times[:len(players)]

            clock = Clock(times, players)

        game = Game(board=board, players=players, bag=bag, dictionary=dictionary, history=history, clock=clock)

        return game

    def _get_letters_to_draw(self, lang: str) -> list[Letter]:
        """This method returns the letters to draw.

        :param lang: The language
        :type lang: str
        :return: The letters to draw
        :rtype: list[Letter]
        """

        assert lang in ['en', 'fr'], "lang must be 'en' or 'fr'"

        letters = []
        SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
        SCRABBLE_PATH = os.path.dirname(os.path.dirname(SCRIPT_PATH))
        RESOURCES_PATH = os.path.join(SCRABBLE_PATH, "resources")
        BAGS_PATH = os.path.join(RESOURCES_PATH, "bags", "super")

        file_path = os.path.join(BAGS_PATH, lang + ".txt")

        with open(file_path, 'r') as file:
            for line in file:
                value, letter, nb = line.split()
                for i in range(int(nb)):
                    _letter = None
                    if str(letter) == "Joker":
                        _letter = Letter(blank=True)
                    else:
                        _letter = Letter(str(letter), int(value))
                    letters.append(_letter)

        return letters







