from copy import deepcopy
from enum import Enum

from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Board import Board
from scrabble.Model.Clock import Clock
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.History import History
from scrabble.Model.Player import Player


class GameObject(Enum):
    BOARD = 0
    PLAYERS = 1
    BAG = 2
    DICTIONARY = 3
    HISTORY = 4
    CLOCK = 5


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
    :param history: The history of the game
    :type history: History
    """

    def __init__(self, board: Board, players: list[Player], bag: BagOfLetters, dictionary: Dictionary,
                 history: History = None, clock: Clock = None):
        """Constructor method"""
        assert isinstance(board, Board), "board must be a Board object"
        assert isinstance(players, list) and all(isinstance(player, Player)
                                                 for player in players), "players must be a list of Player objects"
        assert isinstance(
            bag, BagOfLetters), "bag must be a BagOfLetters object"
        assert isinstance(
            dictionary, Dictionary), "dictionary must be a Dictionary object"
        assert history is None or isinstance(
            history, History), "history must be a History object"
        assert clock is None or isinstance(
            clock, Clock), "clock must be a Clock object"

        self._board = board
        self._players = players
        self._nb_players = len(players)
        self._bag = bag
        self._current_player: Player = players[0]
        self._dictionary = dictionary
        self._history = history or History()
        self._clock = clock
        self._end = EndType.NOT_ENDED

    def get_nb_players(self) -> int:
        """This method returns the number of players.

        :return: The number of players
        :rtype: int
        """
        return self._nb_players

    def get_board(self) -> Board:
        """This method returns the game board.

        :return: The game board
        :rtype: Board
        """
        return self._board

    def get_players(self) -> list[Player]:
        """This method returns the list of players.

        :return: The list of players
        :rtype: list[Player]
        """
        return self._players

    def get_bag(self) -> BagOfLetters:
        """This method returns the bag of letters.

        :return: The bag of letters
        :rtype: BagOfLetters
        """
        return self._bag

    def get_dictionary(self) -> Dictionary:
        """This method returns the game dictionary.

        :return: The game dictionary
        :rtype: Dictionary
        """
        return self._dictionary

    def get_current_player(self) -> Player:
        """This method returns the current player.

        :return: The current player
        :rtype: Player
        """
        return self._current_player

    def get_player_by_id(self, player_id: int) -> Player:
        """This method returns the player with the given id.

        :param player_id: The id of the player
        :type player_id: int
        :return: The player with the given id
        :rtype: Player
        """
        assert isinstance(player_id, int), "id must be an int"

        for player in self._players:
            if player.get_id() == player_id:
                return player

        assert False, "No player with the given id"

    def get_history(self) -> History:
        """This method returns the history of the game.

        :return: The history of the game
        :rtype: History
        """
        return self._history

    def get_clock(self) -> Clock:
        """This method returns the clock of the game.

        :return: The clock of the game
        :rtype: Clock
        """
        return self._clock

    def is_blitz(self) -> bool:
        """This method returns True if the game is a blitz game.

        :return: True if the game is a blitz game
        :rtype: bool
        """
        return self._clock is not None

    def get_end(self) -> EndType:
        """This method returns the end of the game.

        :return: The end of the game
        :rtype: EndType
        """
        return self._end

    def set_end(self, end: EndType) -> None:
        """This method sets the end of the game.

        :param end: The end of the game
        :type end: EndType
        
        """
        assert isinstance(end, EndType), "end must be an EndType object"
        self._end = end

    def set_current_player(self, player: Player, handle_clock: bool = False) -> None:
        """This method sets the current player, if handle_clock is True, it will stop the
        current player clock and start the new player clock.

        :param player: The player to set as current player
        :type player: Player

        :param handle_clock: Whether to start the clock or not
        :type handle_clock: bool

        
        """
        assert isinstance(player, Player), "player must be a Player object"

        if self.is_blitz() and handle_clock:
            self._clock.stop(self._current_player)
            self._clock.start(player)

        self._current_player = player

    def set_current_player_by_id(self, player_id: int, handle_clock: bool = False) -> None:
        """This method sets the current player by id, if handle_clock is True, it will stop the
        current player clock and start the new player clock.

        :param player_id: The id of the player to set as current player
        :type player_id: int

        :param handle_clock: Whether to start the clock or not
        :type handle_clock: bool

        
        """
        assert isinstance(player_id, int), "id must be an int"
        self.set_current_player(self.get_player_by_id(player_id), handle_clock)

    def undo(self) -> bool:
        """This method undoes the last action of the current player.

        :return: True if the action was undone, False otherwise
        :rtype: bool
        """
        history = self.get_history()

        if history.isEmptyUndo():
            return False

        self._history.undo(self)

        return True

    def redo(self) -> bool:
        """This method redoes the last action of the current player.

        :return: True if the action was redone, False otherwise
        :rtype: bool
        """
        history = self.get_history()

        if history.isEmptyRedo():
            return False

        self._history.redo(self)

        return True

    def get_copy(self) -> 'Game':
        """This method returns a copy of the game.

        :return: A copy of the game
        :rtype: Game
        """

        # copy all except the dictionary (too long to copy)
        copy_game = Game(
            deepcopy(self._board),
            deepcopy(self._players),
            deepcopy(self._bag),
            self._dictionary,
            deepcopy(self._history),
            deepcopy(self._clock)
        )

        copy_game._end = self._end
        copy_game._current_player = copy_game.get_player_by_id(
            self._current_player.get_id())

        return copy_game

    def is_equal(self, other: 'Game', except_attributes: list[GameObject] = None) -> bool:
        """This method checks if the game is equal to another game, except for the given attributes.

        :param other: The other game
        :type other: Game
        :param except_attributes: The attributes to ignore
        :type except_attributes: list[GameObject]
        :return: True if the game is equal to the other game, False otherwise
        :rtype: bool
        """
        assert isinstance(other, Game), "other must be a Game object"
        assert except_attributes is None or isinstance(except_attributes, list) and all(isinstance(
            attr, GameObject) for attr in except_attributes), "except_attributes must be a list of GameObject objects"

        if except_attributes is None:
            except_attributes = []

        ret = True

        if GameObject.BOARD not in except_attributes:
            ret = ret and self._board == other.get_board()
        if GameObject.PLAYERS not in except_attributes:
            ret = ret and self._players == other.get_players()
        if GameObject.BAG not in except_attributes:
            ret = ret and self._bag == other.get_bag()
        if GameObject.DICTIONARY not in except_attributes:
            ret = ret and self._dictionary == other.get_dictionary()
        if GameObject.HISTORY not in except_attributes:
            ret = ret and self._history == other.get_history()
        if GameObject.CLOCK not in except_attributes:
            ret = ret and self._clock == other.get_clock()

        # basic check
        ret = ret and self._current_player == other.get_current_player()
        ret = ret and self._end == other.get_end()

        return ret

    def __str__(self):
        msg = "Game(\n"
        msg += "  board=\n"
        msg += str(self._board) + "\n"
        msg += "  current_player=\n"
        msg += str(self._current_player) + "\n"
        msg += "  players=\n"
        for player in self._players:
            msg += str(player) + "\n"
        msg += "  bag=\n"
        msg += str(self._bag) + "\n"
        msg += "  clock=\n"
        msg += str(self._clock) + "\n"
        msg += "  history=\n"
        msg += str(self._history) + "\n"
        msg += ")"

        return msg

    def __eq__(self, other):
        if isinstance(other, Game):
            return self._board == other.get_board() and self._nb_players == other.get_nb_players() \
                and self._players == other.get_players() and self._bag == other.get_bag() \
                and self._current_player == other.get_current_player() and self._dictionary == other.get_dictionary() \
                and self._history == other.get_history() and self._clock == other.get_clock() and self._end == other.get_end()
        return False

    def __ne__(self, other):
        return not self.__eq__(other)
