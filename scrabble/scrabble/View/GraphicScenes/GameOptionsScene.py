import gi
from gi.repository import Gtk

from scrabble.Model.AI.AiType import AiType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.View.GraphicViewConst import *
from scrabble.View.i18n import _
from scrabble.services.Logger import Logger

gi.require_version("Gtk", "3.0")


class GameOptions:
    """This class represents the game options screen.

    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    :param screen: The screen to display
    :type screen: Gtk.Window
    :param logger: The logger
    :type logger: Logger
    """

    def __init__(self, on_button_clicked: callable, screen: Gtk.Window, logger: Logger):
        """Constructor method"""
        self._on_button_clicked = on_button_clicked
        self._screen = screen
        self._logger = logger
        self._logger.debug("GameOptions created")

        self._multipliers = {
            _("seconds"): 1,
            _("minutes"): 60,
            _("hours"): 60 * 60
        }

        # players = [name, ia, blitz_time, blitz_time_unity]
        self._player_name = _("player")
        self._players = [[self._player_name + "1", False, BASE_BLITZ_TIME, _(
            "minutes")], [self._player_name + "2", False, BASE_BLITZ_TIME, _("minutes")]]
        # ai = [[AiType.TACTICAL, {"difficulty":2}, time], [AiType.RANDOM, {}, time], ...]
        self._ai_options = [[None, {"difficulty": 2}, 1], [None, {"difficulty": 2}, 1], [
            None, {"difficulty": 2}, 1], [None, {"difficulty": 2}, 1]]
        self._blitz_bool = False
        self._undo_redo_bool = False
        self._bag_data_bool = False
        self._lang = "en"
        self._gamemode = GameModeType.CLASSIC

    def _clear_window(self):
        """ This method clears the window."""
        for child in self._screen.get_children():
            self._screen.remove(child)

    ####################################################################
    ############################### Getter #############################
    ####################################################################

    def get_player_list(self):
        """ This method returns the list of players.

        :return: The list of players
        :rtype: list[str]
        """
        return [player[0] for player in self._players]

    def get_ia_list(self):
        """ This method returns the list of IA players.

        :return: The list of IA players
        :rtype: list[str]
        """
        return [(i + 1) for i in range(len(self._players)) if self._players[i][1]]

    def get_ai_options(self):
        """ This method returns the list of IA options.

        :return: The list of IA options
        :rtype: list[tuple[str, dict]]
        """
        return [(self._ai_options[i][0], self._ai_options[i][1], self._ai_options[i][2] * 1000) for i in range(len(self._players)) if
                self._players[i][1]]

    def get_lang(self):
        """ This method returns the language.

        :return: The language
        :rtype: str
        """
        return self._lang

    def get_game_mode(self):
        """ This method returns the game mode.

        :return: The game mode
        :rtype: GameModeType
        """
        return self._gamemode

    def get_blitz_times(self):
        """ This method returns the blitz time.

        :return: The blitz time
        :rtype: list[int]
        """
        return [player[2] * self._multipliers[player[3]] for player in self._players]

    def get_blitz_bool(self):
        """ This method returns the blitz bool.

        :return: The blitz bool
        :rtype: bool
        """
        return self._blitz_bool

    def get_undo_redo_bool(self):
        """ This method returns the undo/redo bool.

        :return: The undo/redo bool
        :rtype: bool
        """
        return self._undo_redo_bool

    def get_bag_data_bool(self):
        """ This method returns the bag data bool.

        :return: The bag data bool
        :rtype: bool
        """
        return self._bag_data_bool

    ####################################################################
    ############################### Scene ##############################
    ####################################################################

    def display(self):
        """ This method displays the classic game screen."""

        self._clear_window()
        self._gamemode = GameModeType.CLASSIC

        box = Gtk.Grid()
        box.set_halign(Gtk.Align.FILL)
        box.set_valign(Gtk.Align.FILL)

        box.set_column_spacing(10)

        box.set_name("game-options")

        button = Gtk.Button(label=_("Back"))
        button.connect("clicked", self._on_button_clicked, "menu")
        button.get_style_context().add_class("buttons")
        button.set_name("back")
        button.set_halign(Gtk.Align.START)
        button.set_valign(Gtk.Align.START)
        box.attach(button, 0, 0, 1, 1)

        button = Gtk.Button(label=_("Add player"))
        button.connect("clicked", self._add_player)
        button.get_style_context().add_class("buttons")
        button.set_name("add-player")
        button.set_halign(Gtk.Align.END)
        button.set_valign(Gtk.Align.START)
        box.attach(button, 1, 0, 1, 1)

        box.attach(self._players_box(), 2, 0, 1, 9)

        # options of the game
        lang_selector = Gtk.ComboBoxText()
        lang_selector.append_text(_("English"))
        lang_selector.append_text(_("French"))
        if self._lang == "en":
            lang_selector.set_active(0)
        else:
            lang_selector.set_active(1)
        lang_selector.connect("changed", self._modify_lang)
        lang_selector.set_name("lang")
        lang_selector.set_halign(Gtk.Align.START)
        box.attach(lang_selector, 0, 2, 2, 1)

        gamemode_selector = Gtk.ComboBoxText()
        gamemode_selector.append_text(_("Classic"))
        gamemode_selector.append_text(_("Super Scrabble"))
        if self._gamemode == GameModeType.CLASSIC:
            gamemode_selector.set_active(0)
        else:
            gamemode_selector.set_active(1)
        gamemode_selector.connect("changed", self._modify_gamemode)
        gamemode_selector.set_name("gamemode")
        gamemode_selector.set_halign(Gtk.Align.START)
        box.attach(gamemode_selector, 0, 3, 2, 1)

        blitz_check = Gtk.CheckButton(label=_("Blitz"))
        blitz_check.set_active(self._blitz_bool)
        blitz_check.connect("toggled", self._check_blitz)
        blitz_check.set_name("blitz")
        box.attach(blitz_check, 0, 4, 1, 1)

        undo_redo_check = Gtk.CheckButton(label=_("Undo/Redo"))
        undo_redo_check.set_active(self._undo_redo_bool)
        undo_redo_check.connect("toggled", self._check_undo_redo)
        undo_redo_check.set_name("undo_redo")
        box.attach(undo_redo_check, 1, 4, 1, 1)

        bag_data_check = Gtk.CheckButton(label=_("Data of bag"))
        bag_data_check.set_active(self._bag_data_bool)
        bag_data_check.connect("toggled", self._check_bag_data)
        bag_data_check.set_name("bag-data")
        box.attach(bag_data_check, 0, 5, 1, 1)

        button = Gtk.Button(label=_("Start Game"))
        button.connect("clicked", self._on_button_clicked, "start_game")
        button.get_style_context().add_class("buttons")
        button.set_name("start-game")
        button.set_halign(Gtk.Align.FILL)
        button.set_valign(Gtk.Align.END)
        box.attach(button, 0, 8, 2, 1)

        self._screen.add(box)
        self._screen.show_all()

    def _players_box(self):
        """ This method creates the players box.

        :return: The players box
        :rtype: Gtk.Box
        """
        style_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        style_box.set_name("style-player-box")
        style_box.set_halign(Gtk.Align.FILL)
        style_box.set_valign(Gtk.Align.START)
        style_box.set_vexpand(True)
        style_box.set_hexpand(True)

        players = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        players.set_name("players")
        players.set_halign(Gtk.Align.FILL)
        players.set_valign(Gtk.Align.START)
        players.set_vexpand(True)
        players.set_hexpand(True)
        style_box.pack_start(players, True, True, 0)

        for i in range(len(self._players)):
            player_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
            player_box.set_valign(Gtk.Align.START)
            players.pack_start(player_box, False, False, 0)

            player = Gtk.Entry()
            player.connect("changed", lambda entry: entry.set_text(
                entry.get_text().replace(" ", "")))
            player.set_max_length(30)
            if self._players[i] == f"Player{i + 1}":
                player.set_placeholder_text(self._players[i][0])
            else:
                player.set_text(self._players[i][0])
            player.connect("changed", lambda widget,
                           idx=i: self._modify_player(widget, idx))

            player_box.pack_start(player, True, True, 0)

            # ia
            ia = Gtk.CheckButton(label=_("IA"))
            ia.set_active(self._players[i][1])
            ia.connect("toggled", lambda widget,
                       idx=i: self._check_ia(widget, idx))
            ia.set_halign(Gtk.Align.FILL)
            player_box.pack_start(ia, True, True, 0)

            if self._blitz_bool:
                blitz_time = Gtk.SpinButton()
                blitz_time.set_range(MIN_BLITZ_TIME, MAX_BLITZ_TIME)
                blitz_time.set_value(self._players[i][2])
                adjustement = Gtk.Adjustment(
                    value=self._players[i][2], lower=MIN_BLITZ_TIME, upper=MAX_BLITZ_TIME, step_increment=1,
                    page_increment=10)
                blitz_time.set_adjustment(adjustement)
                blitz_time.connect("value-changed", lambda widget,
                                   idx=i: self._modify_blitz_time(widget, idx))

                player_box.pack_start(blitz_time, False, False, 0)

                time_unity = Gtk.ComboBoxText()
                time_unity.append_text(_("seconds"))
                time_unity.append_text(_("minutes"))
                time_unity.append_text(_("hours"))

                for idx, key in enumerate(self._multipliers.keys()):
                    if key == self._players[i][3]:
                        time_unity.set_active(idx)
                time_unity.connect("changed", self._modify_time_unity, i)
                player_box.pack_start(time_unity, False, False, 0)

            if self._players[i][1]:
                # player when IA
                button = Gtk.Button(label=_("Options"))
                button.get_style_context().add_class("buttons")
                button.connect("clicked", self._on_options_ai_clicked, i)
                button.set_halign(Gtk.Align.END)
                player_box.pack_start(button, False, False, 0)

            button = Gtk.Button(label=_("Remove"))
            button.connect("clicked", self._remove_player, i)
            button.get_style_context().add_class("buttons")
            button.set_halign(Gtk.Align.END)
            player_box.pack_start(button, False, False, 0)

        return style_box

    ####################################################################
    ############################# Functions ############################
    ####################################################################

    def _modify_lang(self, widget):
        """ This method modifies the language.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """

        assert isinstance(
            widget, Gtk.ComboBoxText), "widget must be a Gtk.ComboBoxText"

        lang = widget.get_active_text()
        if lang == _("English"):
            self._lang = "en"
        else:
            self._lang = "fr"

        self._logger.debug("Game language changed to " + self._lang)

    def _modify_gamemode(self, widget):
        """ This method modifies the gamemode.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """

        assert isinstance(
            widget, Gtk.ComboBoxText), "widget must be a Gtk.ComboBoxText"

        gamemode = widget.get_active_text()
        if gamemode == _("Classic"):
            self._gamemode = GameModeType.CLASSIC
        else:
            self._gamemode = GameModeType.SUPER

        self._logger.debug("Game mode changed to " + str(self._gamemode))

    def _check_blitz(self, widget):
        """ This method checks if the player is an IA.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """
        assert isinstance(
            widget, Gtk.CheckButton), "widget must be a Gtk.CheckButton"

        self._blitz_bool = not self._blitz_bool
        self.display()

        self._logger.debug("Blitz changed to " + str(self._blitz_bool))

    def _check_bag_data(self, widget):
        """ This method checks if the user wants to see the bag data.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """
        assert isinstance(
            widget, Gtk.CheckButton), "widget must be a Gtk.CheckButton"

        self._bag_data_bool = not self._bag_data_bool
        self.display()

        self._logger.debug("Bag data changed to " + str(self._bag_data_bool))

    def _check_undo_redo(self, widget):
        """ This method checks if the player is an IA.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """
        assert isinstance(
            widget, Gtk.CheckButton), "widget must be a Gtk.CheckButton"

        self._undo_redo_bool = not self._undo_redo_bool
        self.display()

        self._logger.debug("Undo Redo changed to " + str(self._undo_redo_bool))

    def _check_ia(self, widget, player: int):
        """ This method checks if the player is an IA.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to check
        :type player: int
        """

        assert isinstance(
            widget, Gtk.CheckButton), "widget must be a Gtk.CheckButton"
        assert isinstance(player, int), "player must be a int"

        self._players[player][1] = not self._players[player][1]
        self._ai_options[player] = [AiType.TACTICAL, {
            "difficulty": 2}, 500] if self._players[player][1] else None
        widget.set_active(self._players[player][1])
        self.display()

        self._logger.debug("Player " + str(player) +
                           " is an IA : " + str(self._players[player][1]))

    def _add_player(self, widget):
        """ This method adds a player.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param on_button_clicked: The function to call when a button is clicked
        :type on_button_clicked: callable
        """

        assert isinstance(widget, Gtk.Widget), "widget must be a Gtk.Widget"
        if len(self._players) >= MAX_PLAYER:
            return
        cpt = 1
        name = self._player_name + str(cpt)
        while name in [player[0] for player in self._players]:
            cpt += 1
            name = self._player_name + str(cpt)

        self._players.append([name, False, BASE_BLITZ_TIME, _("minutes")])
        self.display()

        self._logger.debug("Player added")

    def _modify_player(self, widget, player: int):
        """ This method modifies a player.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(widget, Gtk.Entry), "widget must be a Gtk.Entry"
        assert isinstance(player, int), "player must be a int"

        self._players[player][0] = widget.get_text()

        self._logger.debug("Player " + str(player) +
                           " modified to " + self._players[player][0])

    def _remove_player(self, widget, player: int, ):
        """ This method removes a player.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to remove
        :type player: int
        """

        assert isinstance(widget, Gtk.Widget), "widget must be a Gtk.Widget"
        assert isinstance(player, int), "player must be a int"

        if len(self._players) < MIN_PLAYER:
            return

        self._players.pop(player)
        self.display()

        self._logger.debug("Player " + str(player) + " removed")

    def _modify_blitz_time(self, widget, player: int):
        """ This method modifies the blitz time.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(
            widget, Gtk.SpinButton), "widget must be a Gtk.SpinButton"
        assert isinstance(player, int), "player must be a int"

        self._players[player][2] = widget.get_value_as_int()

        self._logger.debug("Player " + str(player) +
                           " blitz time modified to " + str(self._players[player][2]))
        self._logger.debug("Player " + str(player) + " blitz time modified to " + str(
            self._players[player][2] * self._multipliers[self._players[player][3]]) + " ms")

    def _modify_time_unity(self, widget, player: int):
        """ This method modifies the time unity.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(
            widget, Gtk.ComboBoxText), "widget must be a Gtk.ComboBoxText"
        assert isinstance(player, int), "player must be a int"

        time_unity = widget.get_active_text()
        self._players[player][3] = time_unity

        self._logger.debug("Player " + str(player) +
                           " time unity modified to " + time_unity)
        self._logger.debug("Player " + str(player) + " blitz time modified to " +
                           str(self._players[player][2] * self._multipliers[time_unity]) + " ms")

    def _create_ai_options(self, player: int, popover: Gtk.Popover):
        """ This method creates the IA options.

        :param player: The player to modify
        :type player: int
        """

        assert isinstance(player, int), "player must be a int"
        assert isinstance(
            popover, Gtk.Popover), "popover must be a Gtk.Popover"

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

        diff_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)

        # type of IA
        ia_selector = Gtk.ComboBoxText()
        ia_selector.append_text(_("Tactical"))
        ia_selector.append_text(_("Random"))

        if self._ai_options[player][0] == AiType.TACTICAL:
            ia_selector.set_active(0)

        else:
            ia_selector.set_active(1)

        ia_selector.connect("changed", self._modify_ia_type,
                            player, popover, box)
        box.pack_start(ia_selector, True, True, 0)

        # difficulty
        if self._ai_options[player][0] == AiType.TACTICAL:
            diff_box.set_name("difficulty")
            diff_box.set_halign(Gtk.Align.FILL)

            label = Gtk.Label(label=_("Difficulty"))
            label.set_name("difficulty-label")
            label.set_halign(Gtk.Align.START)
            diff_box.pack_start(label, True, True, 0)

            difficulty = Gtk.SpinButton()
            difficulty.set_value(0)
            adjustement = Gtk.Adjustment(
                value=self._ai_options[player][1]["difficulty"], lower=MIN_AI_DIFFICULTY, upper=MAX_AI_DIFFICULTY,
                step_increment=1)
            difficulty.set_adjustment(adjustement)
            difficulty.connect(
                "value-changed", self._modify_ia_difficulty, player)
            diff_box.pack_start(difficulty, True, True, 0)

            box.pack_start(diff_box, True, True, 0)
            
        time_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        time_box.set_name("difficulty")
        time_box.set_halign(Gtk.Align.FILL)
        
        label = Gtk.Label(label=_("Thinking time"))
        label.set_name("difficulty-label")
        label.set_halign(Gtk.Align.START)
        time_box.pack_start(label, True, True, 0)
        
        time_spin = Gtk.SpinButton()
        
        time_spin.set_value(0)
        
        self._logger.debug(str(self._ai_options[player]))
        
        adjustement = Gtk.Adjustment(
            value=self._ai_options[player][2], lower=MIN_THINKING_TIME, upper=MAX_THINKING_TIME,
            step_increment=1)
        time_spin.set_adjustment(adjustement)
        time_spin.connect(
            "value-changed", self._modify_ia_thinking_time, player)
        time_box.pack_start(time_spin, True, True, 0)
        
        label = Gtk.Label(label=_("seconds"))
        label.set_name("difficulty-label")
        label.set_halign(Gtk.Align.END)
        time_box.pack_start(label, True, True, 0)
        
        box.pack_start(time_box, True, True, 0)

        return box

    def _on_options_ai_clicked(self, widget, player: int):
        """ This method modifies the IA options.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(widget, Gtk.Widget), "widget must be a Gtk.Widget"
        assert isinstance(player, int), "player must be a int"

        popover = Gtk.Popover()
        popover.set_relative_to(widget)

        popover.add(self._create_ai_options(player, popover))

        popover.show_all()

        self._logger.debug("IA options for player " + str(player) + " clicked")

    def _modify_ia_type(self, widget, player: int, popover: Gtk.Popover, box: Gtk.Box):
        """ This method modifies the IA type.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(
            widget, Gtk.ComboBoxText), "widget must be a Gtk.ComboBoxText"
        assert isinstance(player, int), "player must be a int"
        assert isinstance(
            popover, Gtk.Popover), "popover must be a Gtk.Popover"
        assert isinstance(box, Gtk.Box), "box must be a Gtk.Box"

        ia_type = widget.get_active_text()
        if ia_type == _("Tactical"):
            self._ai_options[player][0] = AiType.TACTICAL
        else:
            self._ai_options[player][0] = AiType.RANDOM

        popover.remove(box)
        popover.add(self._create_ai_options(player, popover))
        popover.show_all()

        self._logger.debug("Player " + str(player) +
                           " IA type modified to " + ia_type)

    def _modify_ia_difficulty(self, widget, player: int):
        """ This method modifies the IA difficulty.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(
            widget, Gtk.SpinButton), "widget must be a Gtk.SpinButton"
        assert isinstance(player, int), "player must be a int"

        difficulty = widget.get_value_as_int()
        self._ai_options[player][1]["difficulty"] = difficulty

        self._logger.debug("Player " + str(player) +
                           " IA difficulty modified to " + str(difficulty))

    def _modify_ia_thinking_time(self, widget, player: int):
        """ This method modifies the IA thinking time.

        :param widget: The widget clicked
        :type widget: Gtk.Widget
        :param player: The player to modify
        :type player: int
        """

        assert isinstance(
            widget, Gtk.SpinButton), "widget must be a Gtk.SpinButton"
        assert isinstance(player, int), "player must be a int"

        thinking_time = widget.get_value_as_int()
        self._ai_options[player][2] = thinking_time

        self._logger.debug("Player " + str(player) +
                           " IA thinking time modified to " + str(thinking_time))