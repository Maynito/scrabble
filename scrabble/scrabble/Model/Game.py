from scrabble.Model.Board import Board
from scrabble.Model.Player import Player
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Dictionary import Dictionary

from copy import deepcopy


class Game:
    """This class represents the game.

    :param board: The game board
    :type board: Board
    :param players: The list of players
    :type players: list[Player]
    :param bag: The bag of letters
    :type bag: BagOfLetters
    :param dictionary: The dictionary of the game
    :type dictionary: Dictionary
    """

    def __init__(self, board: Board, players: list[Player], bag: BagOfLetters, dictionary : Dictionary):
        """Constructor method"""
        assert isinstance(board, Board), "board must be a Board object"
        assert isinstance(players, list) and all(isinstance(player, Player) for player in players), "players must be a list of Player objects"
        assert isinstance(bag, BagOfLetters), "bag must be a BagOfLetters object"
        assert isinstance(dictionary, Dictionary), "dictionary must be a Dictionary object"

        self.board = board
        self.players = players
        self.bag = bag
        self.current_player : Player = players[0]
        self.dictionary = dictionary



    def get_board(self) -> Board:
        """This method returns the game board.

        :return: The game board
        :rtype: Board
        """
        return self.board

    def get_players(self) -> list[Player]:
        """This method returns the list of players.

        :return: The list of players
        :rtype: list[Player]
        """
        return self.players

    def get_bag(self) -> BagOfLetters:
        """This method returns the bag of letters.

        :return: The bag of letters
        :rtype: BagOfLetters
        """
        return self.bag
    
    def get_dictionary(self) -> Dictionary:
        """This method returns the game dictionary.

        :return: The game dictionary
        :rtype: Dictionary
        """
        return self.dictionary

    def get_current_player(self) -> Player:
        """This method returns the current player.

        :return: The current player
        :rtype: Player
        """
        return self.current_player

    def set_current_player(self, player: Player) -> None:
        """This method sets the current player.

        :param player: The current player
        :type player: Player
        :return: None
        """
        assert isinstance(player, Player), "player must be a Player object"
        self.current_player = player

    def get_copy(self) -> 'Game':
        """This method returns a copy of the game.

        :return: A copy of the game
        :rtype: Game
        """

        return deepcopy(self)


    def __str__(self):
        msg = "Game(\n"
        msg += "  board=\n"
        msg += str(self.board) + "\n"
        msg += "  current_player=\n"
        msg += str(self.current_player) + "\n"
        msg += "  players=\n"
        for player in self.players:
            msg += str(player) + "\n"
        msg += "  bag=\n"
        msg += str(self.bag) + "\n"
        msg += ")"

        return msg

    def __eq__(self, other):
        return self.board == other.board and self.players == other.players and self.bag == other.bag and self.current_player == other.current_player and self.dictionary == other.dictionary

    def __ne__(self, other):
        return not self.__eq__(other)