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
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.TradeLetters import TradeLetters

from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.Save import Save
from scrabble.Communication.Request.Load import Load
from scrabble.Communication.Request.ChangeName import ChangeName

from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType

from scrabble.Communication.Response.ExceptionCode import ExceptionCode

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
        self._game_mode = GameModeType.CLASSIC
        self._undo_redo = False
        self._bag_data_bool = False
        
        self._response_thread = threading.Thread(target=self._process_response, daemon=True)
        self._response_thread.start()

    def run(self):
        """This method runs the view."""

        self._window.title_screen()
                
        self._window.set_default_size(WINDOW_WIDTH, WINDOW_HEIGHT)
        self._window.set_position(Gtk.WindowPosition.CENTER)
        self._window.set_resizable(False)
        
        self._window.set_name("Scrabble")
        
        self._window.connect("key-press-event", self._on_key_press)
        self._window.connect("destroy", self._quit)
        self._window.apply_css()
        Gtk.main()
        
    def _quit(self, widget=None):
        """This method quits the view."""
        self._communication.send_request(Request(RequestType.QUIT, None))
        Gtk.main_quit()
        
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
                self._logger.debug("Refresh " + time.strftime("%H:%M:%S"))
            case Gdk.KEY_F3:
                self._logger.debug("Flag " + time.strftime("%H:%M:%S")) 
            case Gdk.KEY_F1:
                self._logger.debug("Ping " + time.strftime("%H:%M:%S"))
                self._communication.send_request(Request(RequestType.PING, None))
            case Gdk.KEY_F12:
                self._logger.debug("Game " + time.strftime("%H:%M:%S"))    
                self._communication.send_request(Request(RequestType.GAME, None))
        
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
                self._window.set_size_request(WINDOW_WIDTH, WINDOW_HEIGHT)
        
            # menu screen
            case "newgame":
                self._logger.debug("Switch to game options screen")
                self._window.game_options_scene()
            case "load":
                self._logger.debug("Load game")
                self._window.load_game_scene()
            case "about":
                self._logger.debug("About")
                self._window.about_us_screen()
            case "options":
                self._logger.debug("Options")
                self._window.menu_options_screen()
            case "quit":
                self._logger.debug("Quit the game")
                self._quit()
                
            # classic game screen
            case "start_game":
                self._logger.debug("Switch to classic game screen")
                
                player_list = self._window.get_player_list()
                self._logger.debug("Player list: " + str(player_list))
                
                ia_list = self._window.get_ia_list()
                self._logger.debug("IA list: " + str(ia_list))
                
                ia_mode = self._window.get_ai_options()
                self._logger.debug("IA mode: " + str(ia_mode))
                
                lang = self._window.get_lang()
                self._logger.debug("Language: " + lang)
                
                self._game_mode = self._window.get_game_mode()
                self._logger.debug("Game mode: " + str(self._game_mode))
                
                is_blitz = self._window.get_is_blitz()
                self._logger.debug("Blitz: " + str(is_blitz))
                
                blitz_times = self._window.get_blitz_times()
                self._logger.debug("Blitz time: " + str(blitz_times))

                self._undo_redo = self._window.get_undo_redo()
                self._logger.debug("Undo/Redo: " + str(self._undo_redo))
                
                self._bag_data_bool = self._window.get_bag_data_bool()
                self._logger.debug("Bag data: " + str(self._bag_data_bool))
                
                start_game = StartGame(
                    player_names=player_list, 
                    nb_players=len(player_list), 
                    game_language=lang, 
                    game_mode=self._game_mode, 
                    blitz=is_blitz, 
                    blitz_time=blitz_times, 
                    player_ai=ia_list,
                    ai_modes=ia_mode)
                
                self._communication.send_request(Request(RequestType.START_GAME, start_game)) 
                
                
            # load game screen
            case "load_game":
                self._logger.debug("Load game")
                load_path = self._window.get_load_path()
                self._logger.debug("Load path: " + load_path)
                self._communication.send_request(Request(RequestType.LOAD, Load(load_path)))
            
            # play screen
            case "play":
                command = self._window.get_play_command()
                if command:
                    self._logger.debug(f"Play command: {command}")
                    self._communication.send_request(Request(RequestType.ACTION, Action(ActionType.WORD_PLACEMENT, command)))
            case "pass":
                self._logger.debug("Pass")
                self._communication.send_request(Request(RequestType.ACTION, Action(ActionType.PASS)))
            case "trade":
                # recup la list de lettre
                letters = self._window.get_trade_letters()
                self._logger.debug("Trade letters: " + str(letters))
                if letters:
                    self._communication.send_request(Request(RequestType.ACTION, Action(ActionType.TRADE_LETTERS, TradeLetters(letters))))
                self._logger.debug("Trade")
            case "surrender":
                self._logger.debug("Surrender")
                self._communication.send_request(Request(RequestType.ACTION, Action(ActionType.SURRENDER)))
            case "undo":
                self._logger.debug("Undo")
                self._communication.send_request(Request(RequestType.UNDO, None))
            case "redo":
                self._logger.debug("Redo")
                self._communication.send_request(Request(RequestType.REDO, None))
            case "change name":
                self._logger.debug("Change name")
                player_name = self._window.get_player_new_name()
                self._logger.debug(f"Player {player_name}")
                self._communication.send_request(Request(RequestType.CHANGE_NAME, ChangeName(player_name[0], player_name[1])))
                
            case "save":
                self._logger.debug("Save game")
                self._communication.send_request(Request(RequestType.SAVE, Save(self._window.get_save_name())))
            
            case "get game":
                self._logger.debug("Get game")
                self._communication.send_request(Request(RequestType.GAME, None))
                
            case "game quit":
                self._logger.debug("Quit game")
                self._communication.send_request(Request(RequestType.FINISH, None))
                self._window.menu_screen()
                self._window.set_size_request(WINDOW_WIDTH, WINDOW_HEIGHT)
            
            case _:
                self._logger.debug("Unknown action")
        
        self._window.apply_css()
            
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
                self._window.play_screen(self._game, self._game_mode, self._undo_redo, self._bag_data_bool)
            else:
                # score board
                self._logger.debug("Game ended")
                self._window.score_board_scene(self._game)
            self._window.apply_css()
        elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:
            if response.get_response().get_exception_code() == ExceptionCode.TIME_OUT:
                self._game = response.get_response().get_data()
                self._window.play_screen(self._game, self._game_mode, self._undo_redo, self._bag_data_bool)
            else :
                self._logger.debug("Error : " + str(response.get_response())) 
                # TODO : good error message for user
                match response.get_response().get_exception_code().name:
                    case "INVALID_WORDS":
                        self._window.change_feedback(_("Invalid Word"))
                    case "INVALID_POSITION":
                        self._window.change_feedback(_("Invalid Position"))
                    case _:
                        self._window.change_feedback(_("Unknown error"))
        elif response.get_type() == ResponseType.CONTROLLER_SUCCESS:
            self._logger.debug("Success : " + str(response.get_response()))
        elif response.get_type() == ResponseType.PING: 
            self._logger.debug("Ping response: " + str(response.get_response()))

        return None


        


