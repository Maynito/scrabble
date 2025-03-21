import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk
from gi.repository import GLib
import time
import threading

from scrabble.View.View import View
from scrabble.View.GraphicWindowManager import GraphicWindowManager
from scrabble.View.i18n import _
from scrabble.View.GraphicViewConst import *

from scrabble.Model.Game import Game
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.Letter import Letter
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Action.TradeLetters import TradeLetters

from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Request import Request

from scrabble.services.Logger import Logger

class GraphicView(View):
    """This class represents the graphic view of the game.

    :param communication: The communication of the view.
    :type communication: Communication
    :param logger: The logger to use
    :type logger: Logger
    """
    
    def __init__(self, communication: Communication, logger: Logger):
        """Constructor method"""
        
        assert isinstance(communication, Communication), "communication must be a Communication object"
        assert isinstance(logger, Logger), "logger must be a Logger object"
        super().__init__(communication, logger)
        
        self._request_time: int = 0
        self._game: Game | None = None  
        self._window = GraphicWindowManager(self._on_button_clicked, self._logger)
        
        self._response_thread = threading.Thread(target=self._process_response, daemon=True)
        self._response_thread.start()

    def run(self):
        """This method runs the view."""

        self._window.title_screen()
                
        self._window.set_default_size(WINDOW_WIDTH, WINDOW_HEIGHT)
        self._window.set_position(Gtk.WindowPosition.CENTER)
        
        self._window.connect("key-press-event", self._on_key_press)
        self._window.connect("destroy", Gtk.main_quit)
        Gtk.main()
        
    def _on_key_press(self, widget, event):
        """ This method handles the key press event.
        
        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param event: The event that was triggered
        :type event: Gdk.Event
        """
        
        #assert isinstance(widget, Gtk.Widget), "widget must be a Gtk.Widget"
        #assert isinstance(event, Gdk.Event), "event must be a Gdk.Event"
        
        match event.keyval:
            case Gdk.KEY_F11:
                if self._window.get_window().get_state() & Gdk.WindowState.FULLSCREEN:
                    self._window.unfullscreen()
                    self._logger.debug("Unfullscreen")
                else:
                    self._window.fullscreen()
                    self._logger.debug("Fullscreen")
            case Gdk.KEY_F5:
                self._window.apply_css()
                self._logger.debug("Refresh")
            case Gdk.KEY_F3:
                self._logger.debug("Flag " + time.strftime("%H:%M:%S")) 
        
    def _on_button_clicked(self, widget, action):
        """ This method handles the button clicked event.
        
        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param action: The action to perform
        :type action: str        
        """
        if widget != None:
            assert isinstance(widget, Gtk.Widget), "widget must be a Gtk.Widget"
        assert isinstance(action, str), "action must be a str"
        
        match action:
            
            # first screen
            case "menu":
                self._logger.debug("Switch to menu screen")
                self._window.menu_screen()
            
            # menu screen
            case "newgame":
                self._logger.debug("Switch to game options screen")
                self._window.game_options_scene()
            case "load":
                self._logger.debug("Load game")
            case "about":
                self._logger.debug("About")
                self._window.about_us_screen()
            case "options":
                self._logger.debug("Options")
                self._window.menu_options_screen()
            case "quit":
                self._logger.debug("Quit the game")
                Gtk.main_quit()
                
            # classic game screen
            case "start_game":
                self._logger.debug("Switch to classic game screen")
                
                player_list = self._window.get_player_list()
                self._logger.debug("Player list: " + str(player_list))
                
                lang = self._window.get_lang()
                self._logger.debug("Language: " + lang)
                
                game_mode = self._window.get_game_mode()
                self._logger.debug("Game mode: " + str(game_mode))
                
                is_blitz = self._window.get_is_blitz()
                self._logger.debug("Blitz: " + str(is_blitz))
                
                blitz_times = self._window.get_blitz_times()
                self._logger.debug("Blitz time: " + str(blitz_times))
                
                start_game = StartGame(player_names=player_list, nb_players=len(player_list), game_language=lang, game_mode=game_mode, blitz=is_blitz, blitz_time=blitz_times)
                self._communication.send_request(Request(RequestType.START_GAME, start_game)) 
            case "ia":
                print("IA")
            
            # play screen
            case "play":
                command = self._window.get_play_command()
                if command:
                    self._logger.debug("Play command: " + command)
                    self._communication.send_request(self._handle_command(command))
            case "pass":
                self._logger.debug("Pass")
                self._communication.send_request(self._handle_command("pass"))
            case "trade":
                # recup la list de lettre
                letters = self._window.get_trade_letters()
                self._logger.debug("Trade letters: " + str(letters))
                if letters:
                    self._communication.send_request(self._handle_command("trade " + "".join(letters)))
                self._logger.debug("Trade")
            case "surrender":
                self._logger.debug("Surrender")
                self._communication.send_request(self._handle_command("surrender"))
                
            case "get game":
                self._logger.debug("Get game")
                self._communication.send_request(Request(RequestType.GAME, None))
            
            case _:
                self._logger.debug("Unknown action")
        
        self._window.apply_css()
            
        
                

                
                
####################################################################
############################## HANDLES #############################
####################################################################                
                
                
    def _handle_command(self, command: str) -> Request | None:
        """This method handles a command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"

        self._logger.debug("Command handling: " + command)

        command_name = command.split(" ")[0]

        if command_name == "pass":
            return Request(RequestType.ACTION, Action(ActionType.PASS))
        elif command_name == "surrender":
            return Request(RequestType.ACTION, Action(ActionType.SURRENDER))
        elif command_name == "play":
            return self._handle_command_play(command)
        elif command_name == "trade":
            return self._handle_command_trade(command)
        else:
            self._logger.debug("Unknown command")

        return None 
                       
    def _handle_command_play(self, command: str) -> Request | None:
        """This method handles the play command.

        :param command: The command to handle
        :type command: str
        """
        assert isinstance(command, str), "command must be a string"
        
        self._logger.debug("Play command handling: " + command)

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
                print(_("The first word must go through the center of the board marked by #"))
                return None
            if y < int(self._game.get_board().get_height() / 2) < y + len(word) and direction == Direction.HORIZONTAL:
                print(_("The first word must go through the center of the board marked by #"))
                return None

        if len(word) == 0:
            print(_("You must specify a word to play"))
            return None

        # check if the current player has the letters, and get them (currently by left to right, not the best combination)
        word_letters = []
        player_letters = []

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
                letter_in_rack = has_letter(w, rack_letters)
                if letter_in_rack:
                    word_letters.append(letter_in_rack)
                    player_letters.append(letter_in_rack)
                    rack_letters.remove(letter_in_rack)
                else:
                    blank = get_blank(rack_letters)
                    if blank:
                        word_letters.append(blank)
                        player_letters.append(blank)
                        rack_letters.remove(blank)
                    else:
                        print(_("You don't have the letter (or not enough)"), w)
                        return None
            else:
                letter_in_board = self._game.get_board().get_tile(x_i, y_i).get_letter()
                if letter_in_board.get_letter() != w:
                    print(_("You can't place the word here"), w)
                    return None
                word_letters.append(letter_in_board)

        word_placement = WordPlacement(word_letters, player_letters, x, y, direction)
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
            letter_in_rack = has_letter(letter, rack_letters)
            if letter_in_rack:
                letters_to_trade.append(letter_in_rack)
                rack_letters.remove(letter_in_rack)
            else:
                blank = get_blank(rack_letters)
                if blank:
                    letters_to_trade.append(blank)
                    rack_letters.remove(blank)
                else:
                    print(_("You don't have the letter (or not enough)"), letter)
                    return None

        trade_letters = TradeLetters(letters_to_trade)
        return Request(RequestType.ACTION, Action(ActionType.TRADE_LETTERS, trade_letters))

####################################################################
############################ RESPONSES  ############################
####################################################################
         
    def _process_response(self):
        """This method processes the response."""
        while True:
            response = self._communication.receive_response()
            GLib.idle_add(self._handle_response, response)

    def _handle_response(self, response: Response):
        """This method handles a response.

        :param response: The response to handle
        :type response: Response
        """
        assert isinstance(response, Response), "response must be a Response object"

        self._logger.debug("Response handling: " + str(response))

        if response.get_type() == ResponseType.GAME:
            self._game = response.get_response()
            if self._game.get_end() == EndType.NOT_ENDED:
                self._window.play_screen(self._game)
                self._window.apply_css()
            else:
                # score board
                self._logger.debug("Game ended")
                exit(0)
        elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:
            print(_("Error:"), response.get_response().get_message())
        elif response.get_type() == ResponseType.PING:
            print("pong")

        return None


        


