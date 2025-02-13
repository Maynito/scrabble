


class ChangeName:

    """This class represents a request to change the name of a player.

    :param player_id: The id of the player.
    :type player_id: int
    :param name: The new name of the player.
    :type name: str
    """

    def __init__(self, player_id: int, name: str):
        assert isinstance(player_id, int), "player_id must be a int"
        assert isinstance(name, str), "name must be a str"
        self._player_id = player_id
        self._name = name


    def get_player_id(self) -> int:
        """This method returns the id of the player.

        :return: The id of the player
        :rtype: int
        """
        return self._player_id

    def get_name(self) -> str:
        """This method returns the new name of the player.

        :return: The new name of the player
        :rtype: str
        """
        return self._name

    def __str__(self):
        return "ChangeName(" + str(self._player_id) + ", " + str(self._name) + ")"