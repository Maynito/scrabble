from scrabble.Model.Timer import Timer
from scrabble.Model.Player import Player


class Clock:
    """This class represents a clock, it has a timer for each player.

    :param times: The times in seconds for each player (default: 1800 (30 minutes))
    :type times: list[int]
    :param players: The players
    :type players: list[Player]
    """

    def __init__(self, times: list[int], players: list[Player]):
        """Constructor method"""
        assert isinstance(times, list), "times must be a list"
        assert all(isinstance(time, int)
                   for time in times), "times must be a list of int"
        assert isinstance(players, list), "players must be a list"
        assert all(isinstance(player, Player)
                   for player in players), "players must be a list of Player"
        assert len(times) == len(
            players), "times and players must have the same length"
        self._timers = {}
        for i, player in enumerate(players):
            self._timers[player.get_id()] = Timer(times[i])

    def start(self, player: Player):
        """This method starts the timer for the player.

        :param player: The player, must be in the clock
        :type player: Player
        """
        assert isinstance(player, Player), "player must be in the clock"
        assert player.get_id() in self._timers, "Player not in clock"
        self._timers[player.get_id()].start()

    def stop(self, player: Player):
        """This method stops the timer for the player.

        :param player: The player, must be in the clock
        :type player: Player
        """
        assert isinstance(player, Player), "player must be in the clock"
        assert player.get_id() in self._timers, "Player not in clock"
        self._timers[player.get_id()].stop()

    def get_timer(self, player: Player) -> Timer:
        """This method returns the timer for the player.

        :param player: The player, must be in the clock
        :type player: Player
        :return: The timer
        :rtype: Timer
        """
        assert isinstance(player, Player), "player must be in the clock"
        assert player.get_id() in self._timers, "Player not in clock"
        return self._timers[player.get_id()]

    def __str__(self):
        msg = "Clock("
        for player_id, timer in self._timers.items():
            msg += f"{str(player_id)}: {str(timer)}, "
        msg += ")"
        return msg

    def __eq__(self, other):
        if not isinstance(other, Clock):
            return False

        if len(self._timers) != len(other._timers):
            return False

        for player_id, timer in self._timers.items():
            timer_me = timer
            timer_other = other._timers[player_id]

            if timer_me != timer_other:
                return False

        return True
