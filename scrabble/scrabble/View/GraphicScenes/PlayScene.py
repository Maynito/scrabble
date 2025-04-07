import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk
from gi.repository import GLib
from random import shuffle
from time import sleep
import os

from scrabble.Model.Game import Game
from scrabble.Model.Player import Player
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Letter import Letter

from scrabble.Model.GameMode.GameModeType import GameModeType

from scrabble.View.i18n import _, LANGUAGES
from scrabble.View.GraphicViewConst import *
from scrabble.services.TilesColorFunctions import get_tile_color

from scrabble.services.Logger import Logger

class PlayScene:
    """This class represents the play screen.
    
    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    :param screen: The screen to display
    :type screen: Gtk.Window
    :param logger: The logger
    :type logger: Logger
    """
    
    def __init__(self, on_button_clicked : callable, screen : Gtk.Window, logger : Logger):
        """Constructor method"""
        self._on_button_clicked = on_button_clicked
        self._screen = screen
        self._logger = logger
        self._logger.debug("PlayScene created")

        self._game = None

        self._actual_rack = {}
        self._letter_dict = {}
        self._want_trade_letter = (False,[])
        self._current_timer = None
        self._game_mode = GameModeType.CLASSIC
        self._undo_redo = False
        self._dragged_letter_id = None
        self._save_name = None
        self._bag_data = False
        self._print_ai_rack = False
        self._change_name = [[False, None] for _ in range(4)]
        self._play_btn = None

    def _clear_window(self):
        """ This method clears the window."""
        if self._current_timer:
            GLib.source_remove(self._current_timer)
            self._current_timer = None
        
        for child in self._screen.get_children():
            self._screen.remove(child)

        self._logger.debug("Window cleared")
        
    def get_trade_letters(self):
        """This method returns the trade letter

        :return: The trade to letter
        :rtype: list
        """
        
        return self._want_trade_letter
    
    def get_save_name(self):
        """This method returns the save name

        :return: The save name
        :rtype: str
        """
        
        return self._save_name
    
    def switch_trade_letter(self):
        """This method switches the trade letter"""
        
        self._want_trade_letter = (not self._want_trade_letter[0], [])
        self.display(game=self._game)
        self._logger.debug("Trade letter switched")
        
        
    def get_player_new_name(self):
        """This method returns the new name of the player

        :return: The new name of the player
        :rtype: tuple[int, str]
        """
        for i in range(len(self._change_name)):
            if self._change_name[i][1]:
                name = self._change_name[i][1]
                self._change_name[i] = [False, None]
                return (i, name)
        return (None, None)
    

        
    def change_feedback(self, feed_back : str):
        """This method changes the feed back

        :param feed_back: The feed back
        :type feed_back: str
        """
        
        self.display(game=self._game)
        self._play_btn.set_label(feed_back)
        self._play_btn.get_style_context().add_class("btn-on")
        self._play_btn.show_all()
        
        def _wait():
            self._play_btn.set_label(_("Play"))
            self._play_btn.get_style_context().remove_class("btn-on")
            self._play_btn.show_all()
            return False
    
        GLib.timeout_add(3000, _wait)
        self._logger.debug("Feedback changed")
        

####################################################################
############################### Scene ##############################
####################################################################  

    def display(self, game : Game, game_mode = None, rack : list = None, undo_redo : bool = None, bag_data : bool = None):
        """This method displays the play screen.

        :param game: The game
        :type game: Game
        """

        assert isinstance(game, Game), "game must be a Game"

        self._clear_window()

        if game_mode and self._game_mode != game_mode or self._game != game:
            self._game = game
            self._game_mode = game_mode
            self._want_trade_letter = (False, [])

        if game_mode:
            self._game_mode = game_mode

        if undo_redo != None and self._undo_redo != undo_redo:
            self._undo_redo = undo_redo
            
        if bag_data != None and self._bag_data != bag_data:
            self._bag_data = bag_data

        if self._letter_dict == {}:
            self._creat_dict_letter(game.get_dictionary().get_lang())

        screen = Gtk.Grid()
        screen.get_style_context().add_class("play-screen")
        screen.set_halign(Gtk.Align.START)
        screen.set_valign(Gtk.Align.CENTER)

        # score bar 
        bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)

        button = Gtk.Button(label=_("Menu"))
        button.connect("clicked", self._menu_button_clicked)
        button.get_style_context().add_class("buttons")
        button.set_halign(Gtk.Align.START)
        button.set_valign(Gtk.Align.START)
        bar.pack_start(button, False, False, 0)
        
        # current player
        #player = Gtk.Label(label=_("Current player : ") + game.get_current_player().get_name())
        #bar.pack_start(player, True, False, 0)


        screen.attach(bar, 0, 0, 2, 1)
        
        # history
        screen.attach(self._print_history(), 2, 0, 3, 3)

        # board
        screen.attach(self._print_board(), 0, 1, 2, 1)

        # rack
        if not game.get_current_player().is_ai() or self._print_ai_rack:
            if rack:
                screen.attach(self._print_rack(rack), 0, 2, 2, 1)
            else:
                screen.attach(self._print_rack(), 0, 2, 2, 1)
                
        if any([player.is_ai() for player in game.get_players()]) :
            ai_rack_check = Gtk.CheckButton(label=_("AI rack"))
            ai_rack_check.set_active(self._print_ai_rack)
            ai_rack_check.connect("toggled", self._on_ai_rack_clicked)
            ai_rack_check.set_halign(Gtk.Align.END)
            ai_rack_check.set_valign(Gtk.Align.FILL)
            ai_rack_check.set_size_request(BOX_WIDTH, BOX_HEIGHT)
        
            screen.attach(ai_rack_check, 0, 2, 2, 1)


        # actions 
        actions = Gtk.Grid()
        actions.set_halign(Gtk.Align.FILL)
        actions.set_valign(Gtk.Align.END)
        screen.attach(actions, 2, 1, 1, 4)
        actions.set_name("actions")
        
        player_grid = Gtk.Grid()
        player_grid.set_halign(Gtk.Align.FILL)
        player_grid.set_hexpand(True)
        
        bool_tab = [game.get_nb_players() > 3, game.is_blitz(), self._undo_redo, self._bag_data]
        
        if bool_tab.count(True) > 2 and self._game_mode == GameModeType.CLASSIC:
            class_font = "player-class-grid-classic"
        else:
            class_font = "player-class-grid-super"
        
        for i in range(game.get_nb_players()):
            if game.get_current_player() == game.get_players()[i]:
                player_class = f"player-{i+1}"
            else:
                player_class = "player-sleep" 
                
            name_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)    
            player_grid.attach(name_box, 0, -i, 1, 1)
            
            if self._change_name[i][0]:
                
                # créer un entry
                entry = Gtk.Entry()
                entry.set_placeholder_text(game.get_players()[i].get_name())
                entry.connect("activate", self._on_change_name_validate, i)
                name_box.add(entry)
                entry.get_style_context().add_class(player_class)
                entry.get_style_context().add_class("player-class-grid")
                entry.get_style_context().add_class(class_font)
                entry.set_hexpand(True)
                
                entry.connect("changed", lambda entry: entry.set_text(entry.get_text().replace(" ", "")))
                
            else :
                name_btn = Gtk.Button()         
                name_box.add(name_btn)
                name_btn.get_style_context().add_class(player_class)
                name_btn.get_style_context().add_class("player-class-grid")
                name_btn.get_style_context().add_class(class_font)
                name_btn.set_hexpand(True)
                name_btn.get_style_context().add_class("btn-on")
                if not game.get_players()[i].is_ai() :
                    name_btn.connect("clicked", self._on_change_name, i)
                
                player_name = Gtk.Label(label=game.get_players()[i].get_name())
                name_btn.add(player_name)
                
            score = Gtk.Label(label=str(game.get_players()[i].get_score()))
            score.get_style_context().add_class(player_class)
            score.get_style_context().add_class("player-class-grid")
            score.get_style_context().add_class(class_font)
            player_grid.attach(score, 1, -i, 1, 1)
            
            # player timers
            if game.is_blitz():
                clock = game.get_clock().get_timer(game.get_players()[i])
                if clock.get_remaining_time() > 0:
                    if game.get_players()[i].is_surrendered():
                        timer = Gtk.Label(label=_("Out"))
                    else :
                        timer = Gtk.Label(label= str(self._format_time(clock.get_remaining_time())))
                    if game.get_current_player() == game.get_players()[i]:
                        self._current_timer = GLib.timeout_add(1, self._update_timer, timer, clock)
                else:
                    timer = Gtk.Label(label=_("Out"))
                    
                timer.get_style_context().add_class(player_class)
                timer.get_style_context().add_class("player-class-grid")
                timer.get_style_context().add_class(class_font)
                player_grid.attach(timer, 2, -i, 1, 1)
            
        name_header = Gtk.Label(label=_("Names"))
        name_header.get_style_context().add_class("player-box")
        name_header.get_style_context().add_class("player-class-grid")
        name_header.get_style_context().add_class(class_font)
        player_grid.attach(name_header, 0, -game.get_nb_players(), 1, 1)
        
        score_header = Gtk.Label(label=_("Scores"))
        score_header.get_style_context().add_class("player-box")
        score_header.get_style_context().add_class("player-class-grid")
        score_header.get_style_context().add_class(class_font)
        player_grid.attach(score_header, 1, -game.get_nb_players(), 1, 1)
        
        if game.is_blitz():
            timer_header = Gtk.Label(label=_("Timers"))
            timer_header.get_style_context().add_class("player-box")
            timer_header.get_style_context().add_class("player-class-grid")
            timer_header.get_style_context().add_class(class_font)
            player_grid.attach(timer_header, 2, -game.get_nb_players(), 1, 1)
        
        actions.attach(player_grid, 0, -1, 2, 1)
        
        # actions buttons

        if game.is_blitz():
            clock = game.get_clock().get_timer(game.get_current_player())
            
            blitz = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
            blitz.set_name(f"blitz-time-big-{game.get_current_player().get_id() + 1}")
            blitz.get_style_context().add_class("blitz-time-big")
            blitz.set_valign(Gtk.Align.CENTER)

            self._big_clock = Gtk.Label(label= str(self._format_time(clock.get_remaining_time())))
            blitz.pack_start(self._big_clock, False, False, 0)
            
            actions.attach(blitz, 0, 0, 2, 1)
            
        if self._bag_data:
            letters = self._game.get_bag().get_letters()
            num_of_letters = Gtk.Label(label=str(len(letters)) + " " + _("letters left"))
            num_of_letters.set_name("bag-letters-big")
            num_of_letters.set_valign(Gtk.Align.CENTER)
            
            actions.attach(num_of_letters, 0, 1, 2, 1)
             
        if bool_tab.count(True) > 2 and self._game_mode == GameModeType.CLASSIC:
            class_font = "actions-font-size-small"
        else:
            class_font = "actions-font-size-big"

        if self._undo_redo:
            
            button = Gtk.Button(label=_("Undo"))
            button.get_style_context().add_class("buttons")
            button.get_style_context().add_class(class_font)
            
            if game.get_history().isEmptyUndo():
                button.get_style_context().add_class("lock-button")
            else:
                button.connect("clicked", self._on_button_clicked, "undo")
                
            actions.attach(button, 0, 2, 1, 1)
            
            button = Gtk.Button(label=_("Redo"))
            button.get_style_context().add_class("buttons")
            button.get_style_context().add_class(class_font)
            
            if game.get_history().isEmptyRedo():
                button.get_style_context().add_class("lock-button")
            else:
                button.connect("clicked", self._on_button_clicked, "redo")

            actions.attach(button, 1, 2, 1, 1)

        button = Gtk.Button()
        button.get_style_context().add_class("buttons")
        button.get_style_context().add_class(class_font)
        button.set_label(_("Trade"))
        if game.get_current_player().is_ai():
            button.get_style_context().add_class("lock-button")
        else :
            button.connect("clicked", self._on_button_clicked, "trade")
            if self._want_trade_letter[0]:
                button.get_style_context().add_class("btn-on")
                button.set_label(_("Valid"))
                
        actions.attach(button, 0, 3, 1, 1)

        button = Gtk.Button(label=_("Shuffle"))
        button.get_style_context().add_class("buttons")
        button.get_style_context().add_class(class_font)
        if game.get_current_player().is_ai() and not self._print_ai_rack:
            button.get_style_context().add_class("lock-button")
        else :
            button.connect("clicked", self._shuffle_rack)
        actions.attach(button, 1, 3, 1, 1)

        button = Gtk.Button(label=_("Surrend"))
        button.get_style_context().add_class("buttons")
        button.get_style_context().add_class(class_font)
        if game.get_current_player().is_ai() :
            button.get_style_context().add_class("lock-button")
        else :
            button.connect("clicked", self._on_surrender_clicked)
        actions.attach(button, 0, 4, 1, 1)
        
        button = Gtk.Button(label=_("Pass"))
        button.get_style_context().add_class("buttons")
        button.get_style_context().add_class(class_font)
        if game.get_current_player().is_ai():
            button.get_style_context().add_class("lock-button")
        else :
            button.connect("clicked", self._on_button_clicked, "pass")
        actions.attach(button, 1, 4, 1, 1)
        
        
        self._play_btn = Gtk.Button(label=_("Play"))
        self._play_btn.get_style_context().add_class("buttons")
        self._play_btn.get_style_context().add_class(class_font)
        if game.get_current_player().is_ai():
            self._play_btn.get_style_context().add_class("lock-button")
        else :
            self._play_btn.connect("clicked", self._on_button_clicked, "play")
        actions.attach(self._play_btn, 0, 5, 2, 1)
        
        self._screen.add(screen)
        self._screen.show_all()
        
        
    def _print_history(self):
        """This method prints the history on the screen.

        :return: The history
        :rtype: Gtk.Box
        """
        
        history = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        history.set_name("history")
        history.set_valign(Gtk.Align.START)
        history.set_halign(Gtk.Align.FILL)
        history.set_name("history")
        
        game_histo = self._game.get_history().to_dict()["history_stack"]
        
        if self._game_mode == GameModeType.SUPER:
            size = 15
        else:
            size = 10
            
        histo_list = [action for action in game_histo][-size:]   
        histo_view = []
            
        for i in range(size):
            try:
                histo_view.append(histo_list[size-i-1])
            except IndexError:
                histo_view.append("None")
                
        histo_view.reverse()
        
        for action in histo_view:
            label = Gtk.Label()
            
            if action == "None":
                label.set_text("")
                history.pack_start(label, False, False, 0)
                continue
            if action == "Start":
                label.set_text(_("Game started"))
                history.pack_start(label, False, False, 0)
                continue
            
            player = self._game.get_player_by_id(game_histo[action]["playerID"])
            
            mono_action_box = Gtk.Grid()
            mono_action_box.set_halign(Gtk.Align.FILL)
            mono_action_box.set_hexpand(True)
            history.pack_start(mono_action_box, False, False, 0)
            
            index_label = Gtk.Label(label=str(action) + " : ")
            index_label.get_style_context().add_class(f"player-{player.get_id() + 1}-history")
            index_label.set_halign(Gtk.Align.START) 
            mono_action_box.attach(index_label, 0, 0, 1, 1)
            
            name_label = Gtk.Label(label=player.get_name())
            name_label.get_style_context().add_class(f"player-{player.get_id() + 1}-history")
            name_label.set_halign(Gtk.Align.CENTER)
            mono_action_box.attach(name_label, 1, 0, 1, 1)
            
            match game_histo[action]["action"]["action_type"]:
                case "PASS":
                    label.set_text(" " + _("passed"))
                case "SURRENDER":
                    label.set_text(" " + _("surrendered"))
                case "WORD_PLACEMENT":
                    list_word = game_histo[action]['action']['action_data']['word']
                    word = "".join([list_word[letter]["letter"] for letter in list_word])
                    score = game_histo[action]["post_action_data"]["word_score"]
                    
                    if self._game.is_blitz():
                        time = game_histo[action]["post_action_data"]["elapsed_time"]
                        time = self._format_time(time)
                        label.set_text(" " + _("play") + " " + word + " (" + str(score) + ") " + _("in") + " " + time)
                    else :
                        label.set_text(" " + _("play") + " " + word + " (" + str(score) + ")")
                case "TRADE_LETTERS":
                    label.set_text(" " + _("traded"))
                case "TIMEOUT":
                    label.set_text(" " + _("timed out"))
                    
            label.set_hexpand(True)
            label.get_style_context().add_class(f"player-{player.get_id() + 1}-history")
            mono_action_box.attach(label, 2, 0, 1, 1)
        
        return history

    def _print_rack(self, rack : list = None):
        """This method prints the rack on the screen.

        :return: The rack
        :rtype: Gtk.Box
        """

        self._actual_rack = {}

        view_rack = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        view_rack.set_halign(Gtk.Align.CENTER)

        if rack:
            player_rack = rack
        else:
            player_rack = self._game.get_current_player().get_rack().get_letters()

        self._dragged_letter_id = None

        for i in range(len(player_rack)):
            id_letter = f"letter_{i}"

            letter_box = Gtk.EventBox() 
            letter_box.set_size_request(BOX_WIDTH, BOX_HEIGHT)
            letter_box.get_style_context().add_class("event-box-rack")
            
            
            letter_grid = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
            
            letter = player_rack[i].get_letter()
            label = Gtk.Label(label=letter)
            label.get_style_context().add_class("letter_rack")
            
            letter_box.set_name(id_letter)
            
            label.set_valign(Gtk.Align.END)
            label.set_halign(Gtk.Align.END)
            letter_grid.pack_start(label, True, False, 0)

            value_letter = player_rack[i].get_value()
            value = Gtk.Label(label=value_letter)
            value.get_style_context().add_class("value_rack")
            value.set_valign(Gtk.Align.START)
            value.set_halign(Gtk.Align.END)
            letter_grid.pack_start(value, True, False, 0)
            
            letter_box.add(letter_grid)
            letter_box.set_size_request(BOX_WIDTH, BOX_HEIGHT)
            
            if self._want_trade_letter[0]:
                letter_box.connect("button-press-event", self._trade_letter_selector, id_letter, player_rack[i])
                if (id_letter,player_rack[i]) in self._want_trade_letter[1]:
                    letter_box.get_style_context().add_class("want-trade")
                else :
                    letter_box.get_style_context().add_class("rack_letter")
            else :
                letter_box.get_style_context().add_class("rack_letter")
                letter_box.drag_source_set(Gdk.ModifierType.BUTTON1_MASK,
                                            [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)],
                                            Gdk.DragAction.COPY)

                letter_box.connect("drag-data-get", self._on_drag_data_get, letter, id_letter, value_letter)

                letter_box.drag_dest_set(Gtk.DestDefaults.ALL, [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)], Gdk.DragAction.COPY)

                letter_box.connect("drag-data-received", self._swap_letter_dropped)
            
            view_rack.pack_start(letter_box, False, False, 0)
            self._actual_rack[id_letter] = (letter_box, label, player_rack[i].is_blank(), player_rack[i], value)

        return view_rack

    def _print_board(self):
        """This method prints the board on the screen.

        :return: The board
        :rtype: Gtk.Grid
        """

        self._board = {}

        board = self._game.get_board() 

        grid = Gtk.Grid()

        for i in range(board.get_width()):
            for j in range(board.get_height()):
                tile = board.get_tile(i, j)
                frame = Gtk.Frame()
                
                name = ""
                if tile.get_letter() == None:
                    if i == self._game.get_board().get_width() // 2 and j == self._game.get_board().get_height() // 2:
                        name = "center"
                    elif tile.get_letter_multiplier() != 1:
                        name += f"{tile.get_letter_multiplier()}L"
                    elif tile.get_word_multiplier() != 1:
                        name += f"{tile.get_word_multiplier()}W"

                frame.set_size_request(BOX_WIDTH, BOX_HEIGHT)
                letter = tile.get_letter().get_letter() if tile.get_letter() else ""
                board_slot = Gtk.EventBox()
                

                if name:
                    label = Gtk.Label(label=letter if letter else name if name != "center" else "")
                    label.set_valign(Gtk.Align.CENTER)
                    label.set_halign(Gtk.Align.CENTER)
                    label.set_name(name)
                    case_type = f"bonus {name if name != 'center' else ''}"
                else:
                    label = Gtk.Label(label=letter)
                    label.set_valign(Gtk.Align.END)
                    label.set_halign(Gtk.Align.END)   
                    label.get_style_context().add_class("letter_board")
                    case_type = "letter"
                    
                    
                letter_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
                
                letter_box.pack_start(label, True, False, 0)
                
                value_letter = tile.get_letter().get_value() if tile.get_letter() else ""
                value = Gtk.Label(label=value_letter)
                value.set_valign(Gtk.Align.START)
                value.set_halign(Gtk.Align.END)
                letter_box.pack_start(value, False, True, 0)

                board_slot.add(letter_box)
                board_slot.drag_dest_set(Gtk.DestDefaults.ALL, [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)], Gdk.DragAction.COPY)
                board_slot.connect("drag-data-received", self._on_drag_data_received, i, j)

                board_slot.connect("button-press-event", self._on_board_letter_clicked, i, j)

                frame.add(board_slot)
                if letter :
                    frame.get_style_context().add_class("played-letter")
                else :
                    board_slot.get_style_context().add_class("t" + name)
                    if tile.get_letter_multiplier() != 1 or tile.get_word_multiplier() != 1 and name != "center":
                        r, g, b = get_tile_color(tile.get_letter_multiplier(), tile.get_word_multiplier())
                        frame.modify_bg(Gtk.StateType.NORMAL,  Gdk.Color(r, g, b))
                    else:
                        frame.get_style_context().add_class("board-tile")
                   
                grid.attach(frame, i, j, 1, 1)

                self._board[(i, j)] = (board_slot, label, None, case_type, tile, value)

        return grid



####################################################################
######################## Annexe Functions ##########################
####################################################################    

    def _creat_dict_letter(self, lang: str):
        """This method creates the dictionary of the letters

        :param lang: The language
        :type lang: str
        """

        assert lang in LANGUAGES, "lang must be a valid language"

        SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
        SCRABBLE_PATH = os.path.dirname(os.path.dirname(SCRIPT_PATH))
        RESOURCES_PATH = os.path.join(SCRABBLE_PATH, "resources")
        BAGS_PATH = os.path.join(RESOURCES_PATH, "bags")

        if self._game_mode == GameModeType.SUPER:
            MOD_PATH = os.path.join(BAGS_PATH, "super")
        else:
            MOD_PATH = os.path.join(BAGS_PATH, "classic")

        file_path = os.path.join(MOD_PATH, lang + ".txt")

        with open(file_path, 'r') as file:
            for line in file:
                value, letter, _ = line.split()
                if letter != "Joker":
                    self._letter_dict[letter] = value

        self._letter_dict = dict(sorted(self._letter_dict.items()))

    def _shuffle_rack(self, widget):
        """This method shuffles the rack

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        """

        rack = self._game.get_current_player().get_rack().get_letters()
        shuffle(rack)
        self.display(game=self._game, rack=rack)

        self._logger.debug("Rack shuffled")
        
    def _format_time(self, ms: int) -> str:
        """This method formats the time

        :param time: The time in milliseconds
        :type time: int
        :return: The time formatted
        :rtype: str
        """

        assert isinstance(ms, int), "time must be an int"
        
        total_seconds = ms // 1000
        milliseconds = ms % 1000
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        # self._logger.debug(f"Time formatted : {hours:02}:{minutes:02}:{seconds:02}.{milliseconds:03}")

        if hours >= 1:
            return f"{hours:02}:{minutes:02}:{seconds:02}"
        elif minutes >= 1:
            return f"{minutes:02}:{seconds:02}"
        else:
            return f"{seconds}.{milliseconds:03}"
        
    def _update_timer(self, timer, clock):
        """This method updates the timer

        :param timer: The timer
        :type timer: Gtk.Label
        :param clock: The clock
        :type clock: Clock
        """

        assert isinstance(timer, Gtk.Label), "timer must be a Gtk.Label"
        
        time = clock.get_remaining_time()
        time_formated = self._format_time(time)
        timer.set_text(time_formated)
        
        self._big_clock.set_text(time_formated)
        
        if time <= 0:
            self._current_timer = None
            self._on_button_clicked(None, "pass")
            timer.set_text(_("Out"))
            return False
            
        # self._logger.debug("Timer updated")
        
        return True

        
####################################################################
######################### Event Functions ##########################
####################################################################  


    def _on_surrender_clicked (self, widget):
        """This method is called when the surrender button is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        """
        # popover are you sure 

        popover = Gtk.Popover()
        popover.set_relative_to(widget)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        box.get_style_context().add_class("popover")
        popover.add(box)

        label = Gtk.Label(label=_("Are you sure you want to surrender ?"))
        box.pack_start(label, False, False, 0)
        button = Gtk.Button(label=_("Yes"))
        button.connect("clicked", self._on_button_clicked, "surrender")
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)

        button = Gtk.Button(label=_("No"))
        button.connect("clicked", lambda widget: popover.popdown())
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)

        popover.show_all()


    def _trade_letter_selector(self, widget, event, id_letter : str, letter : Letter):
        """This method is called when a letter is clicked to be traded

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param event: The event
        :type event: Gdk.Event
        :param id_letter: The id of the letter
        :type id_letter: str
        :param letter: The letter
        :type letter: str
        """
        
        assert isinstance(id_letter, str), "id_letter must be a str"
        
        if (id_letter,letter) in self._want_trade_letter[1]:
            self._want_trade_letter[1].remove((id_letter, letter))
            self._logger.debug("Letter clicked to be untraded")
        else:
            self._want_trade_letter[1].append((id_letter, letter))
            self._logger.debug("Letter clicked to be traded")
            
        self.display(game=self._game)    
        


    def _on_drag_data_get(self, widget, context, data, info, time, letter, id_letter, value):
        """This method is called when a drag is started

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param context: The context of the drag
        :type context: Gtk.DragContext
        :param data: The data to send
        :type data: Gtk.SelectionData
        :param info: The info
        :type info: int
        :param time: The time
        :type time: int
        :param letter: The letter to drag
        :type letter: str
        :param id_letter: The id of the letter
        :type id_letter: str
        """
        
        assert isinstance(info, int), "info must be a int"
        assert isinstance(time, int), "time must be a int"
        assert isinstance(letter, str), "letter must be a str"
        assert isinstance(id_letter, str), "id_letter must be a str"
        
        data.set_text(f"{letter},{id_letter},{value}", -1)
        widget.set_visible(False) # hide the widget

        self._dragged_letter_id = id_letter  # Stocke l'id de la lettre glissée
        
        self._logger.debug("Letter dragged")

    def _on_drag_data_received(self, widget, context, x, y, data, info, time, i, j):
        """This method is called when a drag is received
        
        :param widget: The widget that received the drag
        :type widget: Gtk.Widget
        :param context: The context of the drag
        :type context: Gtk.DragContext
        :param x: The x position
        :type x: int
        :param y: The y position
        :type y: int
        :param data: The data received
        :type data: Gtk.SelectionData
        :param info: The info
        :type info: int
        :param time: The time
        :type time: int
        :param i: The row of the letter
        :type i: int
        :param j: The column of the letter
        :type j: int
        """
        assert isinstance(x, int), "x must be a int"
        assert isinstance(y, int), "y must be a int"
        assert isinstance(info, int), "info must be a int"
        assert isinstance(time, int), "time must be a int"
        assert isinstance(i, int), "i must be a int"
        assert isinstance(j, int), "j must be a int"

        self._dragged_letter_id = None
        
        received_data = data.get_text()
        new_letter, new_id_letter, new_value = received_data.split(",")
        
        event_box, label, old_id_letter, case_type, tile, old_value = self._board[(i, j)]
        old_letter = label.get_text()
        
        if old_id_letter and old_id_letter in self._actual_rack: # if there is a letter and it is in the rack
            self._return_letter_to_rack(old_letter, old_id_letter) # return the letter to the rack
            return

        if old_id_letter in self._actual_rack or old_id_letter is None: # if the letter is in the rack or the cell is empty
            
            label.set_text(new_letter)
            label.get_style_context().add_class("letter_board")
            old_value.set_text(new_value)
            self._board[(i, j)] = (event_box, label, new_id_letter, case_type, tile, old_value) # update the board
            widget.get_style_context().remove_class("board-tile")
            widget.get_style_context().add_class("letter_dropped")
            
            if new_letter == '?':
                popover = Gtk.Popover()
                popover.set_relative_to(widget)
                
                box = Gtk.Grid()
                box.get_style_context().add_class("popover")
                popover.add(box)
                
                for letter in self._letter_dict:
                    button = Gtk.Button(label=letter)
                    button.connect("clicked", self._on_blank_letter_clicked, widget, letter, popover)
                    button.get_style_context().add_class("buttons")
                    box.attach(button, len(box.get_children()) % 5, len(box.get_children()) // 5, 1, 1)
                popover.show_all()

                
        self._logger.debug("Letter dropped")
                
            
    def _on_blank_letter_clicked(self, widget, event_box, letter, popover):
        """This method is called when a blank letter is clicked
        
        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param event_box: The event box
        :type event_box: Gtk.EventBox
        :param letter: The letter
        :type letter: str
        :param popover: The popover
        :type popover: Gtk.Popover
        """
        
        assert isinstance(letter, str), "letter must be a str"
        
        label = event_box.get_children()[0].get_children()[0]
        label.set_text(letter)
        popover.popdown()
        
        self._logger.debug("Blank letter clicked")
        
    def _return_letter_to_rack(self, letter : str, id_letter : str):
        """This method returns a letter to the rack
        
        :param letter: The letter to return
        :type letter: str
        :param id_letter: The id of the letter
        :type id_letter: str
        """
        
        assert isinstance(letter, str), "letter must be a str"
        assert isinstance(id_letter, str), "id_letter must be a str"
        
        if id_letter in self._actual_rack: # if the letter is in the rack
            event_box, _, _, _, _ = self._actual_rack[id_letter] # get the event box and the label
            event_box.set_visible(True) # make the event box visible
            
        self._logger.debug("Letter returned to rack")
            
    def _on_board_letter_clicked(self, widget, event, i, j):
        """This method is called when a letter on the board is clicked
        
        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param event: The event
        :type event: Gdk.Event
        :param i: The row of the letter
        :type i: int
        :param j: The column of the letter
        :type j: int
        """
        assert isinstance(i, int), "i must be a int"
        assert isinstance(j, int), "j must be a int"
        
        event_box, label, id_letter, mult, tile, value = self._board[(i, j)]
        letter = label.get_text()

        if letter and id_letter in self._actual_rack: # if there is a letter and it is in the rack

            self._return_letter_to_rack(letter, id_letter) # return the letter to the rack
            
            widget.get_style_context().remove_class("letter_dropped")
            
            if mult == "letter": # if it is a letter
                label.set_text("")
                widget.get_style_context().add_class("board-tile")
            else :  # if it is a bonus
                label.set_text(mult.split(" ")[1]) # set the bonus to the label
            label.get_style_context().remove_class("letter_board")
            value.set_text("")
            self._board[(i, j)] = (event_box, label, None, mult, tile, value) # update the board
            
        self._logger.debug("Letter clicked")

    def _swap_letter_dropped(self, widget, context, x, y, data, info, time):
        """Called when a letter is dropped.

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param context: The context of the drag
        :type context: Gtk.DragContext
        :param x: The x position
        :type x: int
        :param y: The y position
        :type y: int
        :param data: The data received
        :type data: Gtk.SelectionData
        :param info: The info
        :type info: int
        :param time: The time
        :type time: int
        """

        if self._dragged_letter_id:
            target_id = widget.get_name()

            rack = self._game.get_current_player().get_rack().get_letters()
            dragged_letter = int(self._dragged_letter_id.split("_")[1])
            target_letter = int(target_id.split("_")[1])

            rack[dragged_letter], rack[target_letter] = rack[target_letter], rack[dragged_letter]

            self.display(game=self._game, rack=rack)
            
            self._dragged_letter_id = None
            
            self._logger.debug(f"Letters swapped: {self._dragged_letter_id} <-> {target_id}")

    def _menu_button_clicked(self, widget):
        """This method is called when the menu button is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        """
        
        popover = Gtk.Popover()
        popover.set_relative_to(widget)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        box.get_style_context().add_class("popover")
        popover.add(box)

        button = Gtk.Button(label=_("Back to game"))
        button.connect("clicked", lambda widget: popover.popdown())
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)
        
        button = Gtk.Button(label=_("Save the game"))
        button.connect("clicked", self._on_save_clicked, popover)
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)

        button = Gtk.Button(label=_("Back to menu"))
        button.connect("clicked", self._on_button_clicked, "game quit")
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)

        popover.show_all()
        
        self._logger.debug("Menu button clicked")
        
    def _on_save_clicked(self, widget, popover):
        """This method is called when the save button is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param popover: The popover
        :type popover: Gtk.Popover
        """
        
        assert isinstance(popover, Gtk.Popover), "popover must be a Gtk.Popover"
        
        # clear popover
        for child in popover.get_children():
            popover.remove(child)
            
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        box.get_style_context().add_class("popover")
        popover.add(box)
        
        # Entry 
        entry = Gtk.Entry()
        entry.set_placeholder_text(_("Enter the name of the save"))
        entry.connect("activate", self._on_save_validate, entry, popover)
        entry.set_name("entry")
        box.pack_start(entry, False, False, 0)
        
        # Save button
        button = Gtk.Button(label=_("Save"))
        button.connect("clicked", self._on_save_validate, entry, popover)
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)
        
        # save from path of the user
        button = Gtk.Button(label=_("Save custom path"))
        # open file chooser
        button.connect("clicked", self._on_file_clicked, popover)
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)
        
        # Cancel button
        button = Gtk.Button(label=_("Cancel"))
        button.connect("clicked", lambda widget: popover.popdown())
        button.get_style_context().add_class("buttons")
        box.pack_start(button, False, False, 0)
        
        popover.show_all()
        
        self._logger.debug("Save button clicked")
        
    def _on_save_validate(self, widget, entry, popover):
        """This method is called when the save button is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param name: The name of the save
        :type name: str
        :param popover: The popover
        :type popover: Gtk.Popover
        """
        
        assert isinstance(entry, Gtk.Entry), "name must be a Gtk.Entry"
        name = entry.get_text()
        
        path = __file__
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.join(path, "resources", "saves", name )
        
        self._save_name = path
        
        self._on_button_clicked(widget, "save")
        
        popover.popdown()
        
        self._logger.debug("Save name : " + path)
        
        
    def _on_file_clicked(self, widget, popover):
        """This method is called when the file button is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param popover: The popover
        :type popover: Gtk.Popover
        """
        
        assert isinstance(popover, Gtk.Popover), "popover must be a Gtk.Popover"
        
        dialog = Gtk.FileChooserDialog(title=_("Save the game"), action=Gtk.FileChooserAction.SAVE)
        dialog.set_current_name(_("Save"))
        
        dialog.add_button("cancel", Gtk.ResponseType.CANCEL)
        dialog.add_button("ok", Gtk.ResponseType.OK)
        
        dialog.show_all()
        
        response = dialog.run()
        if response == Gtk.ResponseType.OK:
            self._save_name = dialog.get_filename()
            self._on_button_clicked(widget, "save")
            self._logger.debug("File name : " + self._save_name)
            
        dialog.destroy()
        popover.popdown()
        
        self._logger.debug("File button clicked")
        
        
    def _on_ai_rack_clicked(self, widget):
        """This method is called when a letter is clicked to be traded

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param event: The event
        :type event: Gdk.Event
        """
        
        assert isinstance(widget, Gtk.Widget), "widget must be a Gtk.Widget"

        self._print_ai_rack = not self._print_ai_rack

        self.display(game=self._game)
        
    def _on_change_name(self, widget, player):
        """This method is called when the button to change the name is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param player: The player
        :type player: Player
        :param name_box: The name box
        :type name_box: Gtk.Entry
        """
        
        assert isinstance(player, int), "player must be a Player"
        
        for i in range (len(self._game.get_players())):
            self._change_name[i][0] = False

        self._change_name[player][0] = True
        
        self.display(game=self._game)
        
        def _reset():
            if self._change_name[player][0]:
                self._change_name[player][0] = False
                self.display(game=self._game)
        
        GLib.timeout_add(10000, _reset)
        self._logger.debug(f"Change name clicked for player {player}")
        
        
    def _on_change_name_validate(self, widget, player):
        """This method is called when the button to change the name is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        :param player: The player
        :type player: Player
        :param name_box: The name box
        :type name_box: Gtk.Entry
        """

        assert isinstance(player, int), "player must be a Player"

        name = widget.get_text()
        
        if name:
            self._change_name[player][1] = name
            self._change_name[player][0] = False
            
            self._on_button_clicked(widget, "change name")
            
            self.display(game=self._game)
            
            self._logger.debug("Name changed to " + name)
            
            
####################################################################
########################## Commands Play ###########################
####################################################################          

    def _is_aligned(self, implied_letters : list) -> bool:
        """This method checks if all the letters are aligned (on the same row or column)

        :param implied_letters: The letters played
        :type implied_letters: list
        :return: True if the letters are aligned, False otherwise
        :rtype: bool
        """
        
        assert isinstance(implied_letters, list), "implied_letters must be a list"
        
        if not implied_letters:
            return False

        rows = {row for row, _, _, _ in implied_letters}
        cols = {col for _, col, _, _ in implied_letters}

        # If all the rows are the same or all the columns are the same
        return len(rows) == 1 or len(cols) == 1



    def _create_implies(self, implied_letters : list, orientation : str) -> list:
        """This method creates the implies of the letters played by add the letters already on the board
        
        :param implied_letters: The letters played
        :type implied_letters: list
        :param orientation: The orientation of the word
        :type orientation: str
        :return: The implies of the letters played
        :rtype: list
        """
        
        assert isinstance(implied_letters, list), "implied_letters must be a list"
        assert isinstance(orientation, Direction), "orientation must be a str"
        
        row, col = implied_letters[0][:2]
        
        implied_letters_check = [(row, col, letter) for row, col, letter, _ in implied_letters]
        
        all_word_letters = []
        
        while (row, col) in self._board:
            tile = self._board[(row, col)]
            letter = tile[1].get_text()
            info = tile[3].split(" ")
            
            is_in = (row, col, letter) in implied_letters_check
            
            if letter and (info[0] != "bonus" or letter != info[1]) and not is_in:
                implied_letters.append((row, col, letter, "None"))
                implied_letters_check.append((row, col, letter))
            else:
                if not is_in:
                    break

            if orientation == Direction.VERTICAL:
                col -= 1
            else:
                row -= 1
                
        implied_letters.sort()
        row, col = implied_letters[0][:2]
              
        while (row, col) in self._board:
            
            tile = self._board[(row, col)]
            l = tile[4].get_letter()
            if l:
                all_word_letters.append(l)
            else :
                letter = self._actual_rack[tile[2]][3]
                if letter.is_blank():
                    letter = Letter(tile[1].get_text(), letter.get_value(), True)
                all_word_letters.append(letter)
                
            if orientation == Direction.VERTICAL:
                col += 1
            else:
                row += 1
                
            if (row, col) not in self._board :
                break
            
            tile = self._board[(row, col)]
            letter = tile[1].get_text()
            info = tile[3].split(" ")
            
            is_in = (row, col, letter) in implied_letters_check
            
            if letter and (info[0] != "bonus" or letter != info[1]) and not is_in:
                implied_letters.append((row, col, letter, "None"))
                implied_letters_check.append((row, col, letter))
            else:
                if not is_in:
                    break

        # Sort the letters played
        implied_letters.sort()
        return all_word_letters, implied_letters

    def get_play_command(self) -> str:
        """This method generates the command to play
        
        :return: The command to play
        :rtype: WordPlacement
        """

        # Find all the letters played
        implied_letters = []
        for (row, col), (event_box, label, id_letter, case_type, tile, value) in self._board.items():
            letter = label.get_text()
            if id_letter and id_letter in self._actual_rack:
                if case_type == "letter" and letter :
                    implied_letters.append((row, col, letter, id_letter))
                if case_type.split(" ")[0] == "bonus" and letter != case_type.split(" ")[1]: # if it is a bonus and the letter is not the bonus
                    implied_letters.append((row, col, letter, id_letter))

        if not implied_letters:
            self._logger.debug("No letter played")
            return None 

        if not self._is_aligned(implied_letters):
            self._logger.debug("The letters are not aligned")
            return None

        # Sort the letters played
        implied_letters.sort()
        # Determine the orientation of the word
        first_row, first_col = implied_letters[0][:2]
        
        # We need at least two letters to determine the orientation
        orientation = Direction.HORIZONTAL
        if len(implied_letters) > 1:
            second_row, _, _, _ = implied_letters[1]
            if first_row == second_row:
                orientation = Direction.VERTICAL
            else:
                orientation = Direction.HORIZONTAL
            
        all_word_letters, implied_letters = self._create_implies(implied_letters, orientation)

        # Determine the orientation of the word
        row, col = implied_letters[0][:2]

        # Find the beginning of the word
        word = []
        
        cpt_contiguous = 0

        while (row, col) in self._board:
            tile = self._board[(row, col)]
            letter = tile[1].get_text()
            info = tile[3].split(" ")
            
            if letter and (info[0] != "bonus" or letter != info[1]):
                cpt_contiguous += 1
                word.append(tile[4].get_letter())

            if orientation == Direction.VERTICAL:
                col += 1    
            else:
                row += 1
                
            if (row, col) not in self._board or not self._board[(row, col)][1].get_text() or self._board[(row, col)][3].split(" ")[0] == "bonus" and self._board[(row, col)][1].get_text() == self._board[(row, col)][3].split(" ")[1]:
                if cpt_contiguous == len(implied_letters):
                    break
                else:
                    self._logger.debug("The letters are not contiguous")
                    return None

        # Convert the coordinates to the Scrabble format
        scrabble_line, scrabble_column = implied_letters[0][:2]
        
        player_letters = []
        
        for i in range(len(implied_letters)):
            if implied_letters[i][3] != "None":
                player_letters.append(i)
        
        command = WordPlacement(all_word_letters, player_letters, scrabble_line, scrabble_column, orientation)
        
        self._logger.debug(f"generated command : {str(command)}")
        
        return command 
