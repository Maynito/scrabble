import time
import random
import copy

from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Communication.Response.SuccessCode import SuccessCode
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.Letter import Letter
from scrabble.View.i18n import _, LANGUAGES, change_language
from scrabble.View.View import View
from scrabble.services.Logger import Logger
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Model.Action.Action import Action
from scrabble.Model.Rack import Rack
from scrabble.Model.Game import Game
from scrabble.Model.Action.Direction import Direction

# for test
_("test_en")


class ConsoleView(View):
    """This class represents the console view of the game. It contains the communication.

    :param communication: The communication of the view.
    :type communication: Communication
    :param logger: The logger to use
    :type logger: Logger
    """

    def __init__(self, communication: Communication, logger: Logger):
        """Constructor method"""
        assert isinstance(
            communication, Communication), "communication must be a Communication object"
        assert isinstance(logger, Logger), "logger must be a Logger object"
        super().__init__(communication, logger)
        self._request_time: int = 0
        self._game: Game | None = None  # The last game received from the controller

    def run(self):
        """This method runs the console view."""
        print(_("Welcome to the Scrabble game!"))

        # Wait for main to send game start to controller
        self._request_time = time.time_ns()
        self._wait_for_response()

        assert self._game is not None, "game not started by the main ???"

        while True:

            if self._game.get_current_player().is_ai():
                self._wait_for_response()
            else:
                print(_("\nPlease enter a command:"))
                command = input(">")
                request = self._handle_command(command)
                if request is not None:
                    self._request_time = time.time_ns()
                    self._communication.send_request(request)
                    self._wait_for_response()

    ###################################################################
    ############################ COMMANDS  ############################
    ###################################################################

    def _handle_command(self, command: str) -> Request | None:
        """This method handles a command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        self._logger.debug("Command handling: " + command)

        command_name = command.split(" ")[0]

        if command_name == "quit":
            return Request(RequestType.QUIT, None)
        elif command_name == "ping":
            return Request(RequestType.PING, None)
        elif command_name == "help":
            self._print_help()
        elif command_name == "lang":
            return self._handle_command_lang(command)

        elif command_name == "pass":
            return Request(RequestType.ACTION, Action(ActionType.PASS))
        elif command_name == "surrender":
            return Request(RequestType.ACTION, Action(ActionType.SURRENDER))
        elif command_name == "play":
            return self._handle_command_play(command)
        elif command_name == "trade":
            return self._handle_command_trade(command)
        elif command_name == "shuffle":
            return self._handle_command_shuffle(command)
        elif command_name == "save":
            return self._handle_command_save(command)
        elif command_name == "load":
            return self._handle_command_load(command)
        elif command_name == "change_name":
            return self._handle_command_change_name(command)
        elif command_name == "undo":
            return Request(RequestType.UNDO, None)
        elif command_name == "redo":
            return Request(RequestType.REDO, None)

        else:
            print(_("Unknown command. '>help' for help."))

        return None

    def _print_help(self):
        """This method prints the help."""
        print("\n###", _("Help"), "###\n")
        print(_("Commands:"))
        print(">play <row><column><direction> <word>\t",
              _("play a word on the board, example: '>play A1h hello' for placing hello horizontally starting at A1"))
        print(">trade <letters>\t\t\t",
              _("trade letters, example: '>trade abc' for trading the letters a, b and c (? for blank)"))
        print(">pass\t\t\t\t\t", _("pass the turn"))
        print(">surrender\t\t\t\t", _("surrender the game"))
        print(">shuffle\t\t\t\t", _("shuffle the rack"))

        print(_("\nOther commands:"))
        print(">help\t\t\t\t\t", _("print this help"))
        print(">lang <language>\t\t\t",
              _("change the language, example: '>lang fr' for French, available languages:") + " " + " ,".join(
                  LANGUAGES))
        print(">quit\t\t\t\t\t", _("quit the game"))
        print(">save <path_to_save>\t\t\t", _("save the game"))
        print(">load <path_to_load>\t\t\t", _("load a game"))
        print(">change_name <player_id> <new_name>\t",
              _("change the name of a player, example: '>change_name 1 John' for changing the name of player 1 to John"))
        print(">undo\t\t\t\t\t", _("undo the last action"))
        print(">redo\t\t\t\t\t", _("redo the last action"))
        # no StarGame, because not relevant, just relaunch the executable

        print("")

    def _handle_command_lang(self, command: str) -> Request | None:
        """This method handles the lang command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "lang", "command must start with 'lang'"
        if len(commands) != 2:
            print(_("Usage") + ": lang <language>")
            return None
        if commands[1] not in LANGUAGES:
            print(_("Unknown language") + ":", commands[1])
            print(_("Available languages") + ":", " ,".join(LANGUAGES))
            return None

        change_language(commands[1])
        self._print_game()

    def _handle_command_play(self, command: str) -> Request | None:
        """This method handles the play command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "play", "command must start with 'play'"

        if len(commands) != 3:
            print(_("Usage") + ": play <row><column><direction> <word>")
            return None

        coordinates = commands[1]
        if len(coordinates) < 3:
            print(_("Usage") + ": play <row><column><direction> <word>")
            return None

        y = ord(coordinates[0].upper()) - ord('A')
        if y < 0 or y >= 26:
            print(_("Row must be a letter between A and Z"))
            return None

        try:
            x = int(coordinates[
                    1:-1]) - 1  # -1 because the board is 0 indexed, [1:-1] to remove the letter and the direction
        except ValueError:
            print(_("Column must be a number"))
            return None

        if x < 0 or x >= 26:
            print(_("Column must be a number between 1 and 26"))
            return None

        direction = coordinates[-1].lower()
        if direction == "h":
            direction = Direction.HORIZONTAL
        elif direction == "v":
            direction = Direction.VERTICAL
        else:
            print(_("Direction must be 'h' or 'v'"))
            return None

        word = commands[2].upper()

        # special check for the first word
        if self._game.get_board().is_blank():
            if x < int(self._game.get_board().get_width() / 2) < x + len(word) and direction == Direction.VERTICAL:
                print(
                    _("The first word must go through the center of the board marked by #"))
                return None
            if y < int(self._game.get_board().get_height() / 2) < y + len(word) and direction == Direction.HORIZONTAL:
                print(
                    _("The first word must go through the center of the board marked by #"))
                return None

        if len(word) == 0:
            print(_("You must specify a word to play"))
            return None

        # check if the current player has the letters, and get them (currently by left to right, not the best combination)
        word_letters = []
        letter_index = []

        current_player = self._game.get_current_player()

        rack_letters = current_player.get_rack().get_letters().copy()

        def has_letter(letter: str, rack_letters: list[Letter]) -> Letter | None:
            for rack_letter in rack_letters:
                if rack_letter.get_letter() == letter:
                    return rack_letter
            return None

        def get_blank(rack_letters: list[Letter]) -> Letter | None:
            for rack_letter in rack_letters:
                if rack_letter.is_blank():
                    return rack_letter
            return None

        inc = {Direction.HORIZONTAL: (1, 0), Direction.VERTICAL: (0, 1)}

        for i, w in enumerate(word):
            x_i = x + i * inc[direction][0]
            y_i = y + i * inc[direction][1]
            if self._game.get_board().get_tile(x_i, y_i).is_empty():
                letter_index.append(i)
                letter_in_rack = has_letter(w, rack_letters)
                if letter_in_rack:
                    word_letters.append(letter_in_rack)
                    rack_letters.remove(letter_in_rack)
                else:
                    blank = get_blank(rack_letters)
                    if blank:
                        rack_letters.remove(blank)
                        copy_blank = copy.deepcopy(blank)
                        copy_blank.set_blank_letter(w)
                        word_letters.append(copy_blank)
                    else:
                        print(
                            _("You don't have the letter (or not enough)"), "<"+w+">")
                        return None
            else:
                letter_in_board = self._game.get_board().get_tile(x_i, y_i).get_letter()
                if letter_in_board.get_letter() != w:
                    print(_("You can't place the word here"))
                    return None
                word_letters.append(letter_in_board)

        word_placement = WordPlacement(
            word_letters, letter_index, x, y, direction)
        return Request(RequestType.ACTION, Action(ActionType.WORD_PLACEMENT, word_placement))

    def _handle_command_trade(self, command: str) -> Request | None:
        """This method handles the trade command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "trade", "command must start with 'trade'"

        if len(commands) != 2:
            print(_("Usage") + ": trade <letters>")
            return None

        letters = commands[1]
        letters = letters.upper()
        letters = list(letters)

        if len(letters) == 0:
            print(_("You must specify at least one letter to trade"))
            return None

        # check if the current player has the letters
        current_player = self._game.get_current_player()

        letters_to_trade = []

        rack_letters = current_player.get_rack().get_letters().copy()

        def has_letter(letter: str, rack_letters: list[Letter]) -> Letter | None:
            for rack_letter in rack_letters:
                if rack_letter.get_letter() == letter:
                    return rack_letter
            return None

        def get_blank(rack_letters: list[Letter]) -> Letter | None:
            for rack_letter in rack_letters:
                if rack_letter.is_blank():
                    return rack_letter
            return None

        for letter in letters:

            if letter == "?":
                blank = get_blank(rack_letters)
                if blank:
                    letters_to_trade.append(blank)
                    rack_letters.remove(blank)
                else:
                    print(_("You don't have a blank letter"))
                    return None

            else:
                letter_in_rack = has_letter(letter, rack_letters)
                if letter_in_rack:
                    letters_to_trade.append(letter_in_rack)
                    rack_letters.remove(letter_in_rack)
                else:
                    print(_("You don't have the letter (or not enough)"),
                          "<"+letter+">")
                    return None

        trade_letters = TradeLetters(letters_to_trade)
        return Request(RequestType.ACTION, Action(ActionType.TRADE_LETTERS, trade_letters))

    def _handle_command_shuffle(self, command: str) -> Request | None:
        """This method handles the shuffle command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "shuffle", "command must start with 'shuffle'"

        print("")

        # show current player
        current_player = self._game.get_current_player()
        print("###", _("turn of"), "(" + str(current_player.get_id()) + ")",
              current_player.get_name(), "###")
        print(_("rack") + ":", end=" ")

        letters = current_player.get_rack().get_letters()
        random.shuffle(letters)
        for letter in current_player.get_rack():
            if not letter.is_blank():
                print(letter.get_letter(), end=" ")
            else:
                print('?', end=" ")

        print("")

    def _handle_command_save(self, command: str) -> Request | None:
        """This method handles the save command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "save", "command must start with 'save'"

        if len(commands) != 2:
            print(_("Usage") + ": save <path_to_save>")
            return None

        if len(commands[1]) == 0:
            print(_("You must specify a file to load"))
            return None

        save = Save(commands[1])
        return Request(RequestType.SAVE, save)

    def _handle_command_load(self, command: str) -> Request | None:
        """This method handles the load command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "load", "command must start with 'load'"

        if len(commands) != 2:
            print(_("Usage") + ": load <path_to_load>")
            return None

        if len(commands[1]) == 0:
            print(_("You must specify a file to load"))
            return None

        load = Load(commands[1])
        return Request(RequestType.LOAD, load)

    def _handle_command_change_name(self, command: str) -> Request | None:
        """This method handles the change_name command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        commands = command.split(" ")
        assert commands[0] == "change_name", "command must start with 'change_name'"

        if len(commands) != 3:
            print(_("Usage") + ": change_name <player_id> <new_name>")
            return None

        try:
            player_id = int(commands[1])
        except ValueError:
            print(_("player_id must be a number"))
            print(_("Usage") + ": change_name <player_id> <new_name>")
            return None

        player_id = int(commands[1])

        ret = False
        for player in self._game.get_players():
            if player.get_id() == player_id:
                ret = True
                break

        if not ret:
            print(_("player_id must be a valid player id"))
            print(_("Usage") + ": change_name <player_id> <new_name>")
            return None

        new_name = commands[2]
        if len(new_name) == 0:
            print(_("You must specify a new name"))
            return None

        change_name = ChangeName(player_id, new_name)
        return Request(RequestType.CHANGE_NAME, change_name)

    ####################################################################
    ############################ RESPONSES  ############################
    ####################################################################

    def _wait_for_response(self):
        """This method waits for a response and handles it."""
        response = self._communication.receive_response()

        elapsed_time = (time.time_ns() - self._request_time)
        if elapsed_time > 100_000:
            elapsed_time_ms = elapsed_time / 1_000_000.0
            self._logger.debug(f"Response time: {elapsed_time_ms:.2f} ms")
        else:
            self._logger.debug(f"Response time: {elapsed_time} ns")

        self._handle_response(response)

    def _handle_response(self, response: Response):
        """This method handles a response.

        :param response: The response to handle
        :type response: Response
        """
        assert isinstance(
            response, Response), "response must be a Response object"

        self._logger.debug("Response handling: " + str(response))

        if response.get_type() == ResponseType.PING:
            exit(1)

        elif response.get_type() == ResponseType.GAME:
            self._game = response.get_response()
            if self._game.get_end() == EndType.NOT_ENDED:
                self._print_game()
            else:
                self._print_scoreboard()
                exit(0)

        elif response.get_type() == ResponseType.CONTROLLER_SUCCESS:

            success_code = response.get_response().get_success_code()
            data = response.get_response().get_data()

            if success_code == SuccessCode.QUIT:
                print(_("Quitting the game"))
                exit(0)

            elif success_code == SuccessCode.SAVE:
                print(_("Game saved"))

        elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:

            exception_code = response.get_response().get_exception_code()
            data = response.get_response().get_data()

            if exception_code == ExceptionCode.CRITICAL_ERROR:
                print(_("Critical error"))
                exit(1)
            elif exception_code == ExceptionCode.AI_INVALID_PARAM:
                print(_("Invalid AI parameter"))
                exit(1)

            elif exception_code == ExceptionCode.TIME_OUT:
                print(_("Too long to play, you have no more time"))
                self._game = data
                if self._game.get_end() == EndType.NOT_ENDED:
                    self._print_game()
                else:
                    self._print_scoreboard()
                    exit(0)
                return

            elif exception_code == ExceptionCode.AI_TURN:
                print(_("You cannot play, it's the turn of the AI"))
                return

            else:
                print(_("Error:"), exception_code)

        elif response.get_type() == ResponseType.PING:
            print("pong")

        return

    def _get_human_readable_time(self, time: int) -> str:
        """This method returns the time in a human readable format.

        :param time: The time in milliseconds
        :type time: int

        :return: The time in a human readable format
        :rtype: str
        """
        assert isinstance(time, int), "time must be an integer"

        # check hour, minute, second, millisecond
        hour = time // 3600_000
        time = time % 3600_000
        minute = time // 60_000
        time = time % 60_000
        second = time // 1_000
        time = time % 1_000
        millisecond = time

        ret = ""

        if hour > 0:
            ret += str(hour) + "h"
        if minute > 0:
            ret += str(minute) + "m"
        if second > 0:
            ret += str(second) + "s"
        if millisecond > 0 and hour == 0 and minute == 0 and second < 10:
            ret += str(millisecond) + "ms"

        return ret

    def _print_game(self):
        """This method prints the board.
        """
        assert self._game is not None, "game must not be None"
        assert isinstance(self._game, Game), "game must be a Game object"

        print("")

        # show players

        print("###", _("Players"), "###\n")

        players = self._game.get_players()
        print("| ", end="")
        for player in players:
            msg = "(" + str(player.get_id()) + ") " + \
                player.get_name() + " [ " + str(player.get_score()) + " ]"

            if self._game.is_blitz():
                player_timer = self._game.get_clock().get_timer(player)
                remaining_time = player_timer.get_remaining_time()
                msg += " " + _("time") + ": "
                msg += _("Time out") if remaining_time <= 0 else self._get_human_readable_time(remaining_time)

            if player.is_surrendered():
                msg += " (surrendered)"

            print(msg, end=" | ")

        print("")
        print("\n###", _("Board"), "###\n")

        # show board
        board = self._game.get_board()
        print("  ", end="")
        for y in range(int(board.get_width() / 10)):
            print(" " * 18 + str((y + 1) * 10), end="")

        print("\n  ", end="")
        for y in range(1, board.get_width() + 1):
            print(y % 10, end=" ")
        print("")

        for y in range(board.get_height()):
            print(chr(ord('A') + y), end=" ")
            for x in range(board.get_width()):
                letter = board.get_tile(x, y).get_letter()
                if letter:
                    print(letter.get_letter(), end=" ")
                else:
                    if y == int(board.get_height() / 2) and x == int(board.get_width() / 2):
                        print("#", end=" ")
                    else:
                        print("_", end=" ")
            print("")

        print("")

        # show remaining letters in bag
        print(_("Remaining letters in the bag") +
              ":", len(self._game.get_bag()))

        print("")

        # show current player
        current_player = self._game.get_current_player()

        if current_player.is_ai():
            print("###", _("turn of the AI"), current_player.get_name(), "###")
        else:
            print("###", _("turn of"), "(" + str(current_player.get_id()
                                                 ) + ")", current_player.get_name(), "###")

            if self._game.is_blitz():
                player_timer = self._game.get_clock().get_timer(current_player)
                print(_("Time remaining") + ":",
                      self._get_human_readable_time(player_timer.get_remaining_time()))

            print(_("rack") + ":", end=" ")
            for letter in current_player.get_rack():
                if not letter.is_blank():
                    print(letter.get_letter(), end=" ")
                else:
                    print('?', end=" ")

        print("")
        print("")

    def _print_scoreboard(self):
        """This method prints the scoreboard.
        """
        assert self._game is not None, "game must not be None"
        assert isinstance(self._game, Game), "game must be a Game object"

        print("\n###", _("Scoreboard"), "###\n")

        players = self._game.get_players()

        players.sort(key=lambda x: x.get_rank())

        for player in players:
            print(_("Rank:"), player.get_rank(), _("Player") + ":", player.get_name(), _("Score") +
                  ":", player.get_score(), "(surrendered)" if player.is_surrendered() else "")

        print("")

        end_dict = {
            EndType.FINAL_PLAY: _("by Final play"),
            EndType.FORFEIT: _("by Forfeit"),
            EndType.BLOCKING: _("by Blocking"),
            EndType.REFUSAL_TO_PLAY: _("by Refusal to play"),
            EndType.NO_MORE_TIME: _("by No more time"),
        }

        print(_("Game is over"), end_dict[self._game.get_end()])

        print("")
