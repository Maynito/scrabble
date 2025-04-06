import time


class Timer:
    """This class represents a timer for a player.

    :param time: The time in seconds, must be greater than 0 (default: 1800 (30 minutes))
    :type time: int
    """


    def __init__(self, time: int = 1800):
        """Constructor method"""
        assert isinstance(time, int), "time must be an int"
        assert time > 0, "time must be greater than 0"
        self._initial_time = time
        self._start_time = None
        self._remaining_time = time * 1000 # to milliseconds
        self._running = False


    def start(self):
        """This method starts the timer.
        It is not possible to start the timer if it is already started or finished."""
        assert self._start_time is None, "Timer already started"
        assert not self.is_finished(), "Timer already finished"
        self._start_time = time.time_ns()
        self._running = True

    def stop(self) -> int:
        """This method stops the timer and returns the time elapsed in milliseconds.
        Timer must be started.

        :return: The time elapsed in milliseconds
        :rtype: int
        """
        assert self._start_time is not None, "Timer not started"
        elapsed = self.get_elapsed_time()
        if elapsed > self._remaining_time:
            elapsed = self._remaining_time
        self._remaining_time -= elapsed
        self._start_time = None
        self._running = False

        return elapsed

    def is_running(self) -> bool:
        """This method returns whether the timer is running.

        :return: True if the timer is running, False otherwise
        :rtype: bool
        """
        return self._running

    def add(self, time: int):
        """This method adds time to the timer.

        :param time: The time to add in milliseconds
        :type time: int
        """
        assert isinstance(time, int), "time must be an int"
        assert time >= 0, "time must be greater than or equal to 0"

        self._remaining_time += time


    def reduce(self, time: int):
        """This method reduces time to the timer. If the time is negative, it is set to 0.

        :param time: The time to reduce in milliseconds
        :type time: int
        """
        assert isinstance(time, int), "time must be an int"
        assert time >= 0, "time must be greater than or equal to 0"

        self._remaining_time -= time
        if self._remaining_time < 0:
            self._remaining_time = 0


    def get_initial_time(self) -> int:
        """This method returns the initial time in milliseconds.

        :return: The initial time in milliseconds
        :rtype: int
        """
        return self._initial_time * 1000

    
    def get_start_time(self) -> int:
        """This method returns the start time in milliseconds.
        Timer must be started.

        :return: The start time in milliseconds
        :rtype: int
        """
        return self._start_time


    def get_remaining_time(self) -> int:
        """This method returns the remaining time in milliseconds.
        May stop the timer if it is finished.

        :return: The remaining time in milliseconds (>= 0)
        :rtype: int
        """

        ret = self._remaining_time
        if self._running:
            ret -= self.get_elapsed_time()

        if ret <= 0:
            if self._running:
                self.stop()
            return 0

        return ret



    def is_finished(self) -> bool:
        """This method returns whether the timer is finished.
        May stop the timer if it is finished.

        :return: True if the timer is finished, False otherwise
        :rtype: bool
        """

        return self.get_remaining_time() <= 0


    def get_elapsed_time(self) -> int:
        """This method returns the elapsed time in milliseconds.
        Timer must be started.

        :return: The elapsed time in milliseconds (>= 0 and <= remaining time)
        :rtype: int

        """
        assert self._start_time is not None, "Timer not started"
        ret = (time.time_ns() - self._start_time) // 1_000_000
        if ret < 0:
            ret = 0
        if ret > self._remaining_time:
            ret = self._remaining_time

        return ret

    def set_remaining_time(self, time: int):
        """This method sets the remaining time in milliseconds.

        :param time: The remaining time in milliseconds
        :type time: int
        """
        assert isinstance(time, int), "time must be an int"
        assert time >= 0, "time must be greater than or equal to 0"

        self._remaining_time = time

    def set_start_time(self, time: int|None):
        """This method sets the start time in milliseconds.
        Timer must be started.

        :param time: The start time in milliseconds
        :type time: int
        """

        assert isinstance(time, int|None), "time must be an int"
        if time is not None:
            assert time >= 0, "time must be greater than or equal to 0"  
            self._start_time = time
        else:
            self._start_time = None
       
       

    def set_initial_time(self, time: int):
        """This method sets the initial time in milliseconds.

        :param time: The initial time in milliseconds
        :type time: int
        """
        assert isinstance(time, int), "time must be an int"
        assert time > 0, "time must be greater than 0"

        self._initial_time = time

    def set_running(self, running: bool):
        """This method sets the running state of the timer.

        :param running: The running state
        :type running: bool
        """
        assert isinstance(running, bool), "running must be a bool"

        self._running = running


    def __str__(self):
        return "Timer(" + str(self._initial_time) + ", " + str(self.get_remaining_time()) + ", " + str(self.is_finished()) + ")"

    def __eq__(self, other):
        if not isinstance(other, Timer):
            return False

        return self._initial_time == other._initial_time and self._remaining_time == other._remaining_time and self._running == other._running
