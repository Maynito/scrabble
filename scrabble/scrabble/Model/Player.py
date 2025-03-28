from scrabble.Model.AI.Ai import Ai
from scrabble.Model.Rack import Rack


class Player:
    """This class represents a player in the game.

    :param id: The id of the player
    :type id: int
    :param name: The name of the player
    :type name: str
    :param rack: The rack of the player
    :type rack: Rack
    :param score: The score of the player
    :type score: int
    :param nb_skips: The number of skip of the player
    :type nb_skips: int

    """

    def __init__(self, id: int, name: str, rack: Rack, score: int = 0, nb_skips: int = 0, ai: Ai = None):
        """Constructor method"""
        assert isinstance(id, int), "id must be an int"
        assert isinstance(name, str), "name must be a str"
        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(score, int), "score must be an int"
        assert isinstance(nb_skips, int), "nb_skips must be an int"
        self._id = id
        self._name = name
        self._rack = rack
        self._score = score
        self._nb_skips = nb_skips
        self._surrendered = False
        self._rank = -1
        self._ai = ai

    def is_ai(self) -> bool:
        """This method returns True if the player is an AI, False otherwise.

        :return: True if the player is an AI, False otherwise
        :rtype: bool
        """
        return self._ai is not None

    def get_ai(self) -> Ai:
        """This method returns the AI of the player.

        :return: The AI of the player
        :rtype: Ai
        """
        return self._ai

    def get_id(self) -> int:
        """This method returns the id of the player.

        :return: The id of the player
        :rtype: int
        """
        return self._id

    def get_name(self) -> str:
        """This method returns the name of the player.

        :return: The name of the player
        :rtype: str
        """
        return self._name

    def get_rack(self) -> Rack:
        """This method returns the rack of the player.

        :return: The rack of the player
        :rtype: Rack
        """
        return self._rack

    def get_score(self) -> int:
        """This method returns the score of the player.

        :return: The score of the player
        :rtype: int
        """
        return self._score

    def is_surrendered(self) -> bool:
        """This method returns the surrendered status of the player.

        :return: The surrendered status of the player
        :rtype: bool
        """
        return self._surrendered

    def get_nb_skips(self) -> int:
        """This method returns the number of consecutive skips of the player.

        :return: The number of consecutive skips of the player
        :rtype: int
        """
        return self._nb_skips

    def get_rank(self) -> int:
        """This method returns the rank of the player.

        :return: The rank of the player
        :rtype: int
        """
        return self._rank

    def set_rank(self, rank: int) -> None:
        """This method sets the rank of the player.
        Only if the player is not already ranked.

        :param rank: The rank to set must be greater than 0
        :type rank: int
        :return: None
        """
        assert isinstance(rank, int), "rank must be an int"
        self._rank = rank

    def set_nb_skips(self, nb_skips: int) -> None:
        """This method sets the number of consecutive skips of the player.

        :param nb_skips: The number of consecutive skips to set
        :type nb_skips: int
        :return: None
        """
        assert isinstance(nb_skips, int), "nb_skips must be an int"
        self._nb_skips = nb_skips

    def add_nb_skips(self) -> None:
        """This method increments the number of consecutive skips of the player by one.

        :return: None
        """
        self._nb_skips += 1

    def reduce_nb_skips(self) -> None:
        """This method decrements the number of consecutive skips of the player by one.

        :return: None
        """
        self._nb_skips -= 1

    def set_surrendered(self, surrendered: bool) -> None:
        """This method sets the surrendered status of the player.

        :param surrendered: The surrendered status to set
        :type surrendered: bool
        :return: None
        """
        assert isinstance(surrendered, bool), "surrendered must be a bool"
        self._surrendered = surrendered

    def set_name(self, name: str) -> None:
        """This method sets the name of the player.

        :param name: The name to set
        :type name: str
        :return: None
        """
        assert isinstance(name, str), "name must be a str"
        self._name = name

    def set_score(self, score: int) -> None:
        """This method sets the score of the player.

        :param score: The score to set
        :type score: int
        :return: None
        """
        assert isinstance(score, int), "score must be an int"
        self._score = score

    def add_score(self, score: int) -> None:
        """This method adds the given score to the player's score.

        :param score: The score to add
        :type score: int
        :return: None
        """
        assert isinstance(score, int), "score must be an int"
        self._score += score

    def __str__(self):
        return "Player(" + str(self._id) + ", " + str(self._name) + ", " + str(self._rack) + ", " + str(
            self._score) + ", "  + str(self._nb_skips) + ", " + str(self._surrendered) + ", " + str(self._rank) + ")"

    def __eq__(self, other):
        if isinstance(other, Player):
            return self._id == other.get_id() and self._name == other.get_name() and self._rack == other.get_rack() and self._score == other.get_score() and self._surrendered == other.is_surrendered() and self._nb_skips == other.get_nb_skips()
        return False

    def __ne__(self, other):
        return not self.__eq__(other)


