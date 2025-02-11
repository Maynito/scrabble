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
    :param surrendered: The surrendered status of the player
    :type surrendered: bool

    """

    def __init__(self, id: int, name: str, rack: Rack, score: int = 0, nb_skips: int = 0):
        """Constructor method"""
        assert isinstance(id, int), "id must be an int"
        assert isinstance(name, str), "name must be a str"
        assert isinstance(rack, Rack), "rack must be a Rack object"
        assert isinstance(score, int), "score must be an int"
        assert isinstance(nb_skips, int), "nb_skips must be an int"
        self.id = id
        self.name = name
        self.rack = rack
        self.score = score
        self.nb_skips = nb_skips
        self.surrendered = False

    def get_id(self) -> int:
        """This method returns the id of the player.

        :return: The id of the player
        :rtype: int
        """
        return self.id

    def get_name(self) -> str:
        """This method returns the name of the player.

        :return: The name of the player
        :rtype: str
        """
        return self.name

    def get_rack(self) -> Rack:
        """This method returns the rack of the player.

        :return: The rack of the player
        :rtype: Rack
        """
        return self.rack

    def get_score(self) -> int:
        """This method returns the score of the player.

        :return: The score of the player
        :rtype: int
        """
        return self.score

    def get_surrendered(self) -> bool:
        """This method returns the surrendered status of the player.

        :return: The surrendered status of the player
        :rtype: bool
        """
        return self.surrendered
    
    def get_nb_skips(self) -> int:
        """This method returns the number of consecutive skips of the player.

        :return: The number of consecutive skips of the player
        :rtype: int
        """
        return self.nb_skips
    
    def set_nb_skips(self, nb_skips: int) -> None:
        """This method sets the number of consecutive skips of the player.

        :param nb_skips: The number of consecutive skips to set
        :type nb_skips: int
        :return: None
        """
        assert isinstance(nb_skips, int), "nb_skips must be an int"
        self.nb_skips = nb_skips

    def add_nb_skips(self) -> None:
        """This method increments the number of consecutive skips of the player by one.

        :return: None
        """
        self.nb_skips += 1

    def set_surrendered(self, surrendered: bool) -> None:
        """This method sets the surrendered status of the player.

        :param surrendered: The surrendered status to set
        :type surrendered: bool
        :return: None
        """
        assert isinstance(surrendered, bool), "surrendered must be a bool"
        self.surrendered = surrendered

    def set_name(self, name: str) -> None:
        """This method sets the name of the player.

        :param name: The name to set
        :type name: str
        :return: None
        """
        assert isinstance(name, str), "name must be a str"
        self.name = name

    def set_score(self, score: int) -> None:
        """This method sets the score of the player.

        :param score: The score to set
        :type score: int
        :return: None
        """
        assert isinstance(score, int), "score must be an int"
        self.score = score

    def add_score(self, score: int) -> None:
        """This method adds the given score to the player's score.

        :param score: The score to add
        :type score: int
        :return: None
        """
        assert isinstance(score, int), "score must be an int"
        self.score += score

    def __str__(self):
        return "Player(" + str(self.id) + ", " + str(self.name) + ", " + str(self.rack) + ", " + str(self.score) + ", " + str(self.surrendered) + ")"

    def __eq__(self, other):
        return self.id == other.id and self.name == other.name and self.rack == other.rack and self.score == other.score and self.surrendered == other.surrendered

    def __ne__(self, other):
        return not self.__eq__(other)


