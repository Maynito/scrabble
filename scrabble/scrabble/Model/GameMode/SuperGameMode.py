import os

from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.AI.Ai_random import RandomAI
from scrabble.Model.AI.Ai_tactical import TacticalAI
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.Game import Game, GameObject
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

    def _get_bag_letters_from_lang(self, lang: str) -> list[Letter]:
        """This method returns the letters to draw.

        :param lang: The language
        :type lang: str
        :return: The letters to draw
        :rtype: list[Letter]
        """

        # add here if new language in bags/super/lang.txt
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

    def init_game(self, start_game: StartGame) -> Game | ControllerException:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game or a ControllerException if the game cannot be initialized
        :rtype: Game | ControllerException
        """
        assert isinstance(
            start_game, StartGame), "start_game must be a StartGame object"

        # Generate the board
        board = self._get_board_classic_extended(21)

        # Generate the bag of letters
        lang = start_game.get_game_language()
        try:
            letters = self._get_bag_letters_from_lang(lang)
        except:
            return ControllerException(ExceptionCode.INVALID_LANGUAGE, None)

        # Generate the bag of letters
        bag = BagOfLetters(letters)

        # Generate the players
        players = self._ask_default_init(start_game, GameObject.PLAYERS)
        if isinstance(players, ControllerException):
            return players

        # Generate the dictionary
        dictionary = self._ask_default_init(start_game, GameObject.DICTIONARY)
        if isinstance(dictionary, ControllerException):
            return dictionary

        # Generate the history
        history = self._ask_default_init(start_game, GameObject.HISTORY)
        if isinstance(history, ControllerException):
            return history

        # Generate the clock
        clock = self._ask_default_init(start_game, GameObject.CLOCK)
        if isinstance(clock, ControllerException):
            return clock

        # fill the players racks
        for player in players:
            player.get_rack().add_multiple(bag.draw(7))

        game = Game(board=board, players=players, bag=bag,
                    dictionary=dictionary, history=history, clock=clock)

        return game

    def __str__(self):
        return "SuperGameMode"
