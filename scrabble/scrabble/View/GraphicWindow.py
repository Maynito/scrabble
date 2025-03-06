import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk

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
        
        self._command_play = []
        
        
    def get_command_play(self):
        """This method returns the command play
        
        :return: The command play
        :rtype: list
        """
        return self._command_play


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
        button.connect("clicked", on_button_clicked, "classic")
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
        
        # rack
        self._print_rack(screen, game)
        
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
        
        button = Gtk.Button(label=_("Shuffle"))
        button.connect("clicked", on_button_clicked, "shuffle")
        actions.attach(button, 3, 0, 1, 1)
        
        button = Gtk.Button(label=_("Surrender"))
        button.connect("clicked", on_button_clicked, "surrender")
        actions.attach(button, 4, 0, 1, 1)
        
        screen.attach(actions, 1, 2, 1, 1)
        
        self.add(screen)
        self.show_all()
        
    
    def _on_drag_data_get(self, widget, context, data, info, time):
        """Envoie les données lors du drag"""
        data.set_text(widget.get_children()[0].get_text(), -1)
        widget.get_children()[0].set_text("")
        self._command_play.append(widget.get_children()[0].get_text())

    def _on_drag_data_received(self, widget, context, x, y, data, info, time):
        """Réception des données lors du drop"""
        widget.set_label(data.get_text())
        
        
    def _print_rack(self, screen : Gtk.Grid, game : Game):
        """This method prints the rack on the screen.
        
        :param screen: The screen where to print the rack
        :type screen: Gtk.Grid
        :param game: The game
        :type game: Game
        """
        
        view_rack = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        
        player_rack = game.get_current_player().get_rack().get_letters()
        
        for i in range(len(player_rack)):
            letter_box = Gtk.EventBox() 
            letter = player_rack[i].get_letter()
            label = Gtk.Label(label="?" if player_rack[i].is_blank() else letter)
            letter_box.add(label)
            letter_box.set_name(letter)
            letter_box.drag_source_set(Gdk.ModifierType.BUTTON1_MASK,
                                        [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)],
                                        Gdk.DragAction.COPY)
            letter_box.connect("drag-data-get", self._on_drag_data_get)
            view_rack.pack_start(letter_box, True, True, 0)
    
        screen.attach(view_rack, 0, 2, 1, 1)
        
        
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
                    name = "center"
                else :
                    name = ""
                
                frame.set_size_request(25, 25)
                letter = tile.get_letter()
                board_slot = Gtk.Label(label=letter if letter else name if name != "center" else "")
                board_slot.set_name(name)
                
                board_slot.drag_dest_set(Gtk.DestDefaults.ALL, [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)], Gdk.DragAction.COPY)
                board_slot.connect("drag-data-received", self._on_drag_data_received)
                
                
                frame.add(board_slot)
                grid.attach(frame, i, j, 1, 1)
                
        screen.attach(grid, 0, 1, 2, 1)
        
        
        provider = Gtk.CssProvider()
        provider.load_from_data(b"""
            #2L { background-color: #FFD700; }
            #3L { background-color: #FFA500; }
            #2W { background-color: #FF0000; }
            #3W { background-color: #800000; }
            #center { background-color: #000000; color: #FFFFFF; }
        """)
        Gtk.StyleContext.add_provider_for_screen(self.get_screen(), provider, Gtk.STYLE_PROVIDER_PRIORITY_USER)
        
                
        
                
        
        
        
