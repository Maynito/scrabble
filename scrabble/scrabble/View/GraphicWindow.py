import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk

from scrabble.Model.Game import Game

from scrabble.View.i18n import _

class GraphicWindow(Gtk.Window):
    def __init__(self):
        """Constructor method"""
        super().__init__(title="Scrabble-2")
        
        self._actual_rack = {}
        self._board = {}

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
        
    
    def _on_drag_data_get(self, widget, context, data, info, time, letter, id_letter):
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
        """
        
        data.set_text(f"{letter},{id_letter}", -1) # set the text to the data
        widget.set_visible(False) # hide the widget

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
        
        received_data = data.get_text()
        new_letter, new_id_letter = received_data.split(",")
        
        event_box, label, old_id_letter, case_type = self._board[(i, j)]
        old_letter = label.get_text()
        
        if old_id_letter and old_id_letter in self._actual_rack: # if there is a letter and it is in the rack
            self._return_letter_to_rack(old_letter, old_id_letter) # return the letter to the rack

        if old_id_letter in self._actual_rack or old_id_letter is None: # if the letter is in the rack or the cell is empty
            label.set_label(new_letter) # set the new letter to the label
            self._board[(i, j)] = (event_box, label, new_id_letter, case_type) # update the board
        
    def _return_letter_to_rack(self, letter : str, id_letter : str):
        """This method returns a letter to the rack
        
        :param letter: The letter to return
        :type letter: str
        :param id_letter: The id of the letter
        :type id_letter: str
        """
        
        if id_letter in self._actual_rack: # if the letter is in the rack
            event_box, label = self._actual_rack[id_letter] # get the event box and the label
            event_box.set_visible(True) # make the event box visible
            label.set_text(letter) # set the letter to the label
            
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
        event_box, label, id_letter, mult = self._board[(i, j)]
        letter = label.get_text()

        if letter and id_letter in self._actual_rack: # if there is a letter and it is in the rack

            self._return_letter_to_rack(letter, id_letter) # return the letter to the rack
            
            if mult == "letter": # if it is a letter
                label.set_text("")
            else :  # if it is a bonus
                label.set_text(mult.split(" ")[1]) # set the bonus to the label
            self._board[(i, j)] = (event_box, label, None, mult) # update the board
        
        
    def _print_rack(self, screen : Gtk.Grid, game : Game):
        """This method prints the rack on the screen.
        
        :param screen: The screen where to print the rack
        :type screen: Gtk.Grid
        :param game: The game
        :type game: Game
        """
        
        self._actual_rack = {}
        
        view_rack = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        
        player_rack = game.get_current_player().get_rack().get_letters()
        
        for i in range(len(player_rack)):
            id_letter = f"letter_{i}"
            letter_box = Gtk.EventBox() 
            letter = player_rack[i].get_letter()
            label = Gtk.Label(label="?" if player_rack[i].is_blank() else letter)
            letter_box.add(label)
            letter_box.set_name(letter)
            letter_box.drag_source_set(Gdk.ModifierType.BUTTON1_MASK,
                                        [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)],
                                        Gdk.DragAction.COPY)
            letter_box.connect("drag-data-get", self._on_drag_data_get, letter, id_letter)
            view_rack.pack_start(letter_box, True, True, 0)
            self._actual_rack[id_letter] = (letter_box, label)
    
        screen.attach(view_rack, 0, 2, 1, 1)
        
        
    def _print_board(self, screen : Gtk.Grid, game : Game):
        """This method prints the board on the screen.
        
        :param screen: The screen where to print the board
        :type screen: Gtk.Grid
        :param game: The game
        :type game: Game
        """
        
        self._board = {}
        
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
                letter = tile.get_letter().get_letter() if tile.get_letter() else ""
                board_slot = Gtk.EventBox()
                    
                if name:
                    label = Gtk.Label(label=letter if letter else name if name != "center" else "")
                    label.set_name(name)
                    case_type = f"bonus {name if name != 'center' else ''}"
                else:
                    label = Gtk.Label(label=letter)
                    
                    case_type = "letter"
                board_slot.add(label)
                board_slot.drag_dest_set(Gtk.DestDefaults.ALL, [Gtk.TargetEntry.new("text/plain", Gtk.TargetFlags.SAME_APP, 0)], Gdk.DragAction.COPY)
                board_slot.connect("drag-data-received", self._on_drag_data_received, i, j)
                
                board_slot.connect("button-press-event", self._on_board_letter_clicked, i, j)
                
                
                frame.add(board_slot)
                grid.attach(frame, i, j, 1, 1)
                
                self._board[(i, j)] = (board_slot, label, None, case_type)
                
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
        
                
        
                
        
        
        


    def _is_aligned(self, implied_letters : list) -> bool:
        """This method checks if all the letters are aligned (on the same row or column)

        :param implied_letters: The letters played
        :type implied_letters: list
        :return: True if the letters are aligned, False otherwise
        :rtype: bool
        """
        
        if not implied_letters:
            return False

        rows = {row for row, col, lettre in implied_letters}
        cols = {col for row, col, lettre in implied_letters}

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
        row, col = implied_letters[0][:2]
        
        while (row, col) in self._board:
            tile = self._board[(row, col)]
            letter = tile[1].get_text()
            info = tile[3].split(" ")
            
            is_in = (row, col, letter) in implied_letters
            
            if letter and (info[0] != "bonus" or letter != info[1]) and not is_in:
                implied_letters.append((row, col, letter))
            else:
                if not is_in:
                    break

            if orientation == "v":
                col -= 1    
            else:
                row -= 1
                
        row, col = implied_letters[0][:2]
              
        while (row, col) in self._board:
            
            if orientation == "v":
                col += 1    
            else:
                row += 1
            
            tile = self._board[(row, col)]
            letter = tile[1].get_text()
            info = tile[3].split(" ")
            
            is_in = (row, col, letter) in implied_letters
            
            if letter and (info[0] != "bonus" or letter != info[1]) and not is_in:
                implied_letters.append((row, col, letter))
            else:
                if not is_in:
                    break

        # Sort the letters played
        implied_letters.sort()
        return implied_letters

    def get_play_command(self) -> str:
        """This method generates the command to play
        
        :return: The command to play
        :rtype: str
        """

        # Find all the letters played
        implied_letters = []
        for (row, col), (event_box, label, id_letter, case_type) in self._board.items():
            letter = label.get_text()
            if id_letter and id_letter in self._actual_rack:
                if case_type == "letter" and letter :
                    implied_letters.append((row, col, letter))
                if case_type.split(" ")[0] == "bonus" and letter != case_type.split(" ")[1]: # if it is a bonus and the letter is not the bonus
                    implied_letters.append((row, col, letter))

        if not implied_letters:
            print("No letter played")
            return None  # No letter played

        if not self._is_aligned(implied_letters):
            print("The letters are not aligned")
            return None

        # Sort the letters played
        implied_letters.sort()

        # Determine the orientation of the word
        first_row, first_col, _ = implied_letters[0]
        
        # We need at least two letters to determine the orientation
        if len(implied_letters) > 1:
            second_row, _, _ = implied_letters[1]
            if first_row == second_row:
                orientation = "v" 
            else:
                orientation = "h" 
        else:
            orientation = "h" # Default orientation
            
            
        implied_letters = self._create_implies(implied_letters, orientation)

        # Determine the orientation of the word
        row, col, _ = implied_letters[0]

        # Find the beginning of the word
        word = ""
        
        cpt_contiguous = 0

        while (row, col) in self._board:
            tile = self._board[(row, col)]
            letter = tile[1].get_text()
            info = tile[3].split(" ")
            
            if letter and (info[0] != "bonus" or letter != info[1]):
                cpt_contiguous += 1
                word += letter

            if orientation == "v":
                col += 1    
            else:
                row += 1
                
            if (row, col) not in self._board or not self._board[(row, col)][1].get_text() or self._board[(row, col)][3].split(" ")[0] == "bonus" and self._board[(row, col)][1].get_text() == self._board[(row, col)][3].split(" ")[1]:
                if cpt_contiguous == len(implied_letters):
                    break
                else:
                    print("the letters are not contiguous!")
                    return None

        # Convert the coordinates to the Scrabble format
        first_row, first_col, _ = implied_letters[0]
        scrabble_column = chr(ord('a') + first_col)  
        scrabble_line = str(first_row + 1) 

        command = f"play {scrabble_column}{scrabble_line}{orientation} {word.upper()}"
        print("command generated :", command)

        return command 
