import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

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


class GraphicWindow(Gtk.Window):
    def __init__(self):
        """Constructor method"""
        super().__init__(title="Scrabble-2")


    def _clear_window(self):
        """ This method clears the window."""
        for child in self.get_children():
            self.remove(child)
    
    def title_screen(self, on_button_clicked : callable):
        """ This method displays the title screen.
        
        :param on_button_clicked: The function to call when a button is clicked
        :type on_button_clicked: callable
        """
        
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        button = Gtk.Button(label=_("Welcome to the Scrabble game!"))
        button.connect("clicked", on_button_clicked, "menu")
        box.pack_start(button, True, True, 0)
        
        self.add(box)
        self.show_all()
        
    def menu_screen(self, on_button_clicked : callable):
        """ This method displays the menu screen.
        
        :param on_button_clicked: The function to call when a button is clicked
        :type on_button_clicked: callable
        """
        self._clear_window()
        
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        button = Gtk.Button(label=_("Play"))
        button.connect("clicked", on_button_clicked, "play")
        box.pack_start(button, True, True, 0)
        
        button = Gtk.Button(label=_("Options"))
        button.connect("clicked", on_button_clicked, "options")
        box.pack_start(button, True, True, 0)
        
        button = Gtk.Button(label=_("Quit"))
        button.connect("clicked", Gtk.main_quit, "quit")
        box.pack_start(button, True, True, 0)
        
        self.add(box)
        self.show_all()
        
        
    def play_screen(self, on_button_clicked : callable, game : Game):
        """ This method displays the play screen.
        
        :param on_button_clicked: The function to call when a button is clicked
        :type on_button_clicked: callable
        :param game: The game
        :type game: Game
        """
        self._clear_window()

        screen = Gtk.Grid()

        # score bar 
        bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        
        button = Gtk.Button(label=_("Menu"))
        button.connect("clicked", on_button_clicked, "menu")
        bar.pack_start(button, True, True, 0)
        
        for i in range(game.get_nb_players()):
            score = Gtk.Label(label=game.get_players()[i].get_name() + " : " + str(game.get_players()[i].get_score()))
            bar.pack_start(score, True, True, 0)
        
        screen.attach(bar, 0, 0, 2, 1)
        
        # board
        
        self._print_board(screen, game)
        
        # rack ligne du bas 
        rack = Gtk.Grid()
        for i in range(len(game.get_current_player().get_rack().get_letters())):
            letter = game.get_current_player().get_rack().get_letters()[i]
            button = Gtk.Button(label=letter.get_letter())
            rack.attach(button, i, 0, 1, 1)
        screen.attach(rack, 0, 2, 1, 1)
        
        # actions 
        actions = Gtk.Grid()
        
        button = Gtk.Button(label=_("Play"))
        button.connect("clicked", on_button_clicked, "play")
        actions.attach(button, 0, 0, 1, 1)
        
        button = Gtk.Button(label=_("Pass"))
        button.connect("clicked", on_button_clicked, "pass")
        actions.attach(button, 1, 0, 1, 1)
        
        button = Gtk.Button(label=_("Exchange"))
        button.connect("clicked", on_button_clicked, "exchange")
        actions.attach(button, 2, 0, 1, 1)
        
        screen.attach(actions, 1, 2, 1, 1)
        
        self.add(screen)
        self.show_all()
        
        
    def _print_board(self, screen : Gtk.Grid, game : Game):
        """This method prints the board on the screen.
        
        :param screen: The screen where to print the board
        :type screen: Gtk.Grid
        :param game: The game
        :type game: Game
        """
        board = game.get_board() 

        grid = Gtk.Grid()

        
        for i in range(board.get_width()):
            for j in range(board.get_height()):
                tile = board.get_tile(i, j)
                frame = Gtk.Frame()
                if tile.get_letter_multiplier() == 2:
                    name = "2L"
                elif tile.get_letter_multiplier() == 3:
                    name = "3L"
                elif tile.get_word_multiplier() == 2:
                    name = "2W"
                elif tile.get_word_multiplier() == 3:
                    name = "3W" 
                elif i == game.get_board().get_width() // 2 and j == game.get_board().get_height() // 2:
                    name = "C"
                else :
                    name = ""
                
                frame.set_size_request(25, 25)
                letter = tile.get_letter()
                label = Gtk.Label(label=letter if letter else name)
                label.set_name(name)
                frame.add(label)
                grid.attach(frame, i, j, 1, 1)
                
        screen.attach(grid, 0, 1, 2, 1)
        
        
        provider = Gtk.CssProvider()
        provider.load_from_data(b"""
            #2L { background-color: #FFD700; }
            #3L { background-color: #FFA500; }
            #2W { background-color: #FF0000; }
            #3W { background-color: #800000; }
            #C { background-color: #000000; color: #FFFFFF; }
        """)
        Gtk.StyleContext.add_provider_for_screen(self.get_screen(), provider, Gtk.STYLE_PROVIDER_PRIORITY_USER)
        
                
        
                
        
        
        
