from abc import ABC
from scrabble.Model.Game import Game
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.Action.Action import Action
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.Board import Board
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile


class GameMode(ABC):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self):
        """Constructor method"""
        assert self.__class__ != GameMode, "You cannot create an instance of GameMode"

    def init_game(self, start_game: StartGame) -> Game:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game
        :rtype: Game
        """

        #todo: implement this method (for now it's juste a test)

        # Generate the players
        players = []
        for i in range(start_game.get_nb_players()):
            _id = i
            name = str(i) if start_game.get_player_names() == [] else start_game.get_player_names()[i]
            rack = Rack([])
            score = 0
            players.append(Player(_id, name, rack, score))

        # Generate the bag of letters
        bag = BagOfLetters([])

        # Generate the board
        board = Board(3,3)
        for i in range(3):
            for j in range(3):
                board.set_tile(i,j, Tile())
        board.fill_tile(1,1, Letter('A', 1))

        # Generate the game
        game = Game(board, players, bag)

        return game





    def is_action_valid(self, action: Action, game: Game) -> bool:
        """This method checks if an action is valid.

        :param action: The action to check
        :type action: Action
        :param game: The game
        :type game: Game
        :return: True if the action is valid, False otherwise
        :rtype: bool
        """
        assert False, "Not implemented yet"

    def apply_action(self, action: Action, game: Game) -> None:
        """This method applies an action to the game.

        :param action: The action to apply
        :type action: Action
        :param game: The game
        :type game: Game
        :return: None
        """
        assert False, "Not implemented yet"

    def get_next_player(self, game: Game) -> Player:
        """This method returns the next player.

        :param game: The game
        :type game: Game
        :return: The next player
        :rtype: Player
        """
        assert False, "Not implemented yet"

    def is_game_over(self, game: Game) -> EndType:
        """This method checks if the game is over.

        :param game: The game
        :type game: Game
        :return: True if the game is over, False otherwise
        :rtype: bool
        """
        assert False, "Not implemented yet"

    def end_game(self, game: Game, end_type: EndType) -> None:
        """This method ends the game.

        :param game: The game
        :type game: Game
        :param end_type: The end type
        :type end_type: EndType
        :return: None
        """
        assert False, "Not implemented yet"







