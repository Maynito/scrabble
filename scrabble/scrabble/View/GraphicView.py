import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk
import time

from scrabble.View.View import View
from scrabble.View.GraphicWindow import GraphicWindow

from scrabble.Model.Game import Game
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Communication.Request.StartGame import StartGame

from scrabble.View.i18n import _, LANGUAGES, change_language

from scrabble.services.Logger import Logger
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.Request import Request

from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType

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
        self._window = GraphicWindow()

    def run(self):
        """This method runs the view."""

        self._window.title_screen(self._on_button_clicked)
                
        self._window.fullscreen()
        self._window.set_default_size(1920, 1080)
        self._window.set_position(Gtk.WindowPosition.CENTER)
        
        self._window.connect("key-press-event", self._on_key_press)
        self._window.connect("destroy", Gtk.main_quit)
        Gtk.main()
        
    def _on_key_press(self, widget, event):
        """ This method handles the key press event."""
        match event.keyval:
            case 65480: # f11 key
                if self._window.get_window().get_state() & Gdk.WindowState.FULLSCREEN:
                    self._window.unfullscreen()
                else:
                    self._window.fullscreen()
            case _:
                print("Unknown key")
        
    def _on_button_clicked(self, widget, action):
        """ This method handles the button clicked event.
        
        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param action: The action to perform
        :type action: str        
        """
        
        match action:
            case "menu":
                self._window.menu_screen(self._on_button_clicked)
                
            case "classic":
                start_game = StartGame(player_names=["Player1", "Player2", "Player3"], nb_players=3)
                self._communication.send_request(Request(RequestType.START_GAME, start_game)) # will be replaced by the true request when the game will be implemented
                self._wait_for_response()
                self._window.play_screen(self._on_button_clicked, self._game)
            case "options":
                print("Options")
            case "quit":
                Gtk.main_quit()
                
            case "play":
                print("Play")
            case "shuffle":
                print("Shuffle")
            case "pass":
                self._communication.send_request(Request(RequestType.ACTION, Action(ActionType.PASS)))
                self._wait_for_response()
                self._window.play_screen(self._on_button_clicked, self._game)
            case "exchange":
                print("Exchange")
            case "surrender":
                self._communication.send_request(Request(RequestType.ACTION, Action(ActionType.SURRENDER)))
                self._wait_for_response()
                self._window.play_screen(self._on_button_clicked, self._game)
            case _:
                print("Unknown action")
        
        
        
####################################################################
############################ RESPONSES  ############################
####################################################################

    def _wait_for_response(self):
        """This method waits for a response and handles it."""
        response = self._communication.receive_response()

        elapsed_time = (time.time_ns() - self._request_time)
        if elapsed_time > 1_000_000:
            self._logger.debug("Response time: " + str(elapsed_time / 1_000_000) + " ms")
        else:
            self._logger.debug("Response time: " + str(elapsed_time) + " ns")

        self._handle_response(response)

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
                pass
                # self._play_screen()
            else:
                pass # score board
                exit(0)
        elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:
            print(_("Error:"), response.get_response().get_message())
        elif response.get_type() == ResponseType.PING:
            print("pong")

        return None


        


