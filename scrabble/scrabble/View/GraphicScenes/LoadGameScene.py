from gi.repository import Gtk
import os
import time

import gi

from scrabble.View.i18n import _
from scrabble.services.Logger import Logger

gi.require_version("Gtk", "3.0")


class LoadGameScene(Gtk.Box):
    """This class represents the load game scene."""

    def __init__(self, on_button_clicked: callable, screen: Gtk.Window, logger: Logger):
        """Constructor method"""

        self._on_button_clicked = on_button_clicked
        self._screen = screen
        self._logger = logger

        self._load_path = None
        self._page = 0

        self._logger.debug("LoadGameScene initialized")

    def _clear_window(self):
        """ This method clears the window."""
        for child in self._screen.get_children():
            self._screen.remove(child)

    ####################################################################
    ############################### Getter #############################
    ####################################################################

    def get_load_path(self) -> str:
        """This method returns the load path of the game.

        :return: The load path of the game
        :rtype: str
        """
        return self._load_path

    ####################################################################
    ############################### Scene ##############################
    ####################################################################

    def display(self):
        """This method displays the load game scene."""

        self._clear_window()

        self._screen.set_size_request(900, 600)

        path = __file__
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.join(path, "resources", "saves")

        box = Gtk.Grid()
        self._screen.add(box)
        box.set_name("load_game_scene")
        box.set_halign(Gtk.Align.FILL)
        box.set_valign(Gtk.Align.FILL)

        ######################## HEADER #########################

        button = Gtk.Button(label=_("Back"))
        box.attach(button, 0, 0, 1, 1)
        button.connect("clicked", self._on_button_clicked, "menu")
        button.get_style_context().add_class("buttons")
        button.set_name("back")
        button.set_halign(Gtk.Align.START)
        button.set_valign(Gtk.Align.START)

        header_label = Gtk.Label(label=_("resources/saves"))
        box.attach(header_label, 1, 0, 1, 1)
        header_label.set_name("header")
        header_label.set_halign(Gtk.Align.CENTER)
        header_label.set_valign(Gtk.Align.START)
        header_label.set_hexpand(True)
        header_label.set_vexpand(True)

        button_file = Gtk.Button(label=_("Find file"))
        box.attach(button_file, 2, 0, 1, 1)
        button_file.connect("clicked", self._on_file_clicked)
        button_file.get_style_context().add_class("buttons")
        button_file.set_name("file")
        button_file.set_halign(Gtk.Align.END)
        button_file.set_valign(Gtk.Align.START)

        ######################## SAVES #########################

        all_saves = self._get_all_saves()

        save_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        box.attach(save_box, 0, 1, 3, 1)
        save_box.set_valign(Gtk.Align.CENTER)
        save_box.set_halign(Gtk.Align.CENTER)
        save_box.set_vexpand(True)
        save_box.set_hexpand(True)

        page_saves_grid = Gtk.Grid()
        save_box.pack_start(page_saves_grid, True, True, 0)
        page_saves_grid.set_valign(Gtk.Align.FILL)
        page_saves_grid.set_halign(Gtk.Align.FILL)
        page_saves_grid.set_vexpand(True)
        page_saves_grid.set_hexpand(True)

        i = 0
        j = 0
        if len(all_saves) != 0:
            for saves in all_saves[self._page]:
                for save in saves:
                    unique_save_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
                    page_saves_grid.attach(unique_save_box, j, i, 1, 1)

                    unique_save_box.get_style_context().add_class("unique_save_box")
                    unique_save_box.set_hexpand(True)
                    unique_save_box.set_vexpand(True)
                    unique_save_box.set_valign(Gtk.Align.FILL)
                    unique_save_box.set_halign(Gtk.Align.FILL)
                    # set la taille
                    unique_save_box.set_size_request(200, 200)

                    name_delete_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
                    name_delete_box.set_halign(Gtk.Align.FILL)
                    name_delete_box.set_valign(Gtk.Align.START)
                    
                    name_label = Gtk.Label(label=save[0])
                    name_delete_box.pack_start(name_label, True, True, 0)
                    name_label.set_halign(Gtk.Align.END)
                    name_label.set_name("name_save")
                    
                    delete_button = Gtk.Button(label="X")
                    name_delete_box.pack_start(delete_button, True, True, 0)
                    delete_button.get_style_context().add_class("btn-on")
                    delete_button.set_halign(Gtk.Align.END)
                    delete_button.connect("clicked", self._delete_save, save[1])
                    
                    unique_save_box.pack_start(name_delete_box, True, True, 0)

                    save_label = Gtk.Label(label=save[1])
                    unique_save_box.pack_start(save_label, True, True, 0)
                    save_label.set_halign(Gtk.Align.CENTER)
                    save_label.set_valign(Gtk.Align.CENTER)
                    save_label.set_name("save")

                    # format le temps
                    file_time = os.path.getctime(os.path.join(path, save[1]))
                    file_time = time.strftime(
                        "%Y-%m-%d %H:%M:%S", time.localtime(file_time))
                    date_label = Gtk.Label(label=_("Date : ") + str(file_time))
                    unique_save_box.pack_start(date_label, True, True, 0)
                    date_label.set_halign(Gtk.Align.CENTER)
                    date_label.set_valign(Gtk.Align.CENTER)
                    date_label.set_name("date")

                    save_button = Gtk.Button(label=_("Load"))
                    unique_save_box.pack_start(save_button, True, True, 0)
                    save_button.get_style_context().add_class("save_button")
                    save_button.set_name("load")
                    save_button.set_halign(Gtk.Align.FILL)
                    save_button.set_valign(Gtk.Align.END)
                    save_button.connect("clicked", self._launch_game, save[1])
                    j += 1
                i += 1
                j = 0
        else:
            no_save_label = Gtk.Label(label=_("No save found"))
            page_saves_grid.attach(no_save_label, 0, 0, 1, 1)
            no_save_label.set_halign(Gtk.Align.CENTER)
            no_save_label.set_valign(Gtk.Align.CENTER)
            no_save_label.set_name("no_save")

        ######################## ARROWS #########################

        arrow_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        box.attach(arrow_box, 0, 2, 3, 1)
        arrow_box.set_valign(Gtk.Align.END)
        arrow_box.set_halign(Gtk.Align.CENTER)
        arrow_box.set_hexpand(True)

        left_arrow = Gtk.Button(label="<")
        arrow_box.pack_start(left_arrow, True, True, 0)
        left_arrow.set_name("left_arrow")
        left_arrow.set_halign(Gtk.Align.CENTER)
        left_arrow.set_valign(Gtk.Align.CENTER)
        left_arrow.connect("clicked", self._previous_page)
        left_arrow.get_style_context().add_class("buttons")

        # num of page
        page_label = Gtk.Label(label=f"{self._page + 1}/{len(all_saves)}")
        arrow_box.pack_start(page_label, True, True, 0)
        page_label.set_name("page_label")
        page_label.set_halign(Gtk.Align.CENTER)
        page_label.set_valign(Gtk.Align.CENTER)

        right_arrow = Gtk.Button(label=">")
        arrow_box.pack_start(right_arrow, True, True, 0)
        right_arrow.set_name("right_arrow")
        right_arrow.set_halign(Gtk.Align.CENTER)
        right_arrow.set_valign(Gtk.Align.CENTER)
        right_arrow.connect("clicked", self._next_page)
        right_arrow.get_style_context().add_class("buttons")

        self._screen.show_all()

    ####################################################################
    ############################# Functions ############################
    ####################################################################

    def _get_all_saves(self) -> list:
        """This method returns all the saves in the save directory.

        :return: The list of all the saves
        :rtype: list
        """

        all_saves = []

        path = __file__
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.join(path, "resources", "saves")

        for file in os.listdir(path):
            if file.endswith(".txt"):
                all_saves.append((None, file))

        if len(all_saves) == 0:
            self._logger.debug("No save found")
        else:
            self._logger.debug(f"Saves found : {all_saves}")

        # sort the saves by date
        all_saves.sort(key=lambda x: os.path.getmtime(
            os.path.join(path, x[1])), reverse=True)

        for i in range(len(all_saves)):
            all_saves[i] = (_("save ") + str(i + 1), all_saves[i][1])

        # format the saves to be displayed in a grid
        # 4 saves per row
        all_saves = [all_saves[i:i + 4] for i in range(0, len(all_saves), 4)]

        # 2 saves per column
        all_saves = [all_saves[i:i + 2] for i in range(0, len(all_saves), 2)]

        return all_saves

    def _launch_game(self, widget: Gtk.Button, save: str) -> None:
        """This method launches the game with the selected save.

        :param widget: The button that was clicked
        :type widget: Gtk.Button
        :param save: The name of the save
        :type save: str
        """
        assert isinstance(widget, Gtk.Button), "widget must be a Gtk.Button"
        assert isinstance(save, str), "save must be a str"

        path = __file__
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.join(path, "resources", "saves")

        self._load_path = os.path.join(path, save)

        self._on_button_clicked(widget, "load_game")

        self._logger.debug(f"Load game : {save}")
        
    def _delete_save(self, widget: Gtk.Button, save: str) -> None:
        """This method deletes the selected save.

        :param widget: The button that was clicked
        :type widget: Gtk.Button
        :param save: The name of the save
        :type save: str
        """
        assert isinstance(widget, Gtk.Button), "widget must be a Gtk.Button"
        assert isinstance(save, str), "save must be a str"

        path = __file__
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.dirname(path)
        path = os.path.join(path, "resources", "saves")

        os.remove(os.path.join(path, save))

        self.display()

        self._logger.debug(f"Delete save : {save}")

    def _next_page(self, widget: Gtk.Button) -> None:
        """This method goes to the next page of saves.

        :param widget: The button that was clicked
        :type widget: Gtk.Button
        """
        assert isinstance(widget, Gtk.Button), "widget must be a Gtk.Button"

        self._page += 1

        if self._page > len(self._get_all_saves()) - 1:
            self._page = 0

        self.display()

        self._logger.debug(f"Next page : {self._page}")

    def _previous_page(self, widget: Gtk.Button) -> None:
        """This method goes to the previous page of saves.

        :param widget: The button that was clicked
        :type widget: Gtk.Button
        """
        assert isinstance(widget, Gtk.Button), "widget must be a Gtk.Button"

        self._page -= 1

        if self._page < 0:
            self._page = len(self._get_all_saves()) - 1

        self.display()

        self._logger.debug(f"Previous page : {self._page}")

    def _on_file_clicked(self, widget):
        """This method is called when the file button is clicked

        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        """

        dialog = Gtk.FileChooserDialog(
            title=_("Load a game"), action=Gtk.FileChooserAction.OPEN)

        filter_text = Gtk.FileFilter()
        filter_text.set_name("Fichiers texte")
        filter_text.add_mime_type("text/plain")
        dialog.add_filter(filter_text)

        dialog.add_button("cancel", Gtk.ResponseType.CANCEL)
        dialog.add_button("ok", Gtk.ResponseType.OK)

        dialog.show_all()

        response = dialog.run()
        if response == Gtk.ResponseType.OK:
            self._load_path = dialog.get_filename()
            self._on_button_clicked(widget, "load_game")

        dialog.destroy()

        self._logger.debug("File button clicked")
        self._logger.debug("File name : " + self._load_path)
