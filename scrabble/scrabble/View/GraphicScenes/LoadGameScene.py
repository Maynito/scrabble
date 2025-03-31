import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
import os

from scrabble.View.i18n import _
from scrabble.View.GraphicViewConst import *

from scrabble.services.Logger import Logger


class LoadGameScene(Gtk.Box):
    """This class represents the load game scene."""

    def __init__(self, on_button_clicked : callable, screen : Gtk.Window, logger : Logger):
        """Constructor method"""

        self._on_button_clicked = on_button_clicked
        self._screen = screen
        self._logger = logger
        
        self._load_path = None
        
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
        
        box = Gtk.Grid()
        box.set_halign(Gtk.Align.FILL)
        box.set_valign(Gtk.Align.FILL)
        
        
        button = Gtk.Button(label=_("Back"))
        button.connect("clicked", self._on_button_clicked, "menu")
        button.get_style_context().add_class("buttons")
        button.set_name("back")
        button.set_halign(Gtk.Align.START)
        button.set_valign(Gtk.Align.START)
        box.attach(button, 0, 0, 1, 1)
        
        all_saves = self._get_all_saves()
        
        save_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        save_box.set_valign(Gtk.Align.CENTER)
        save_box.set_halign(Gtk.Align.CENTER)
        box.attach(save_box, 1, 1, 1, 1)
        
        for save in all_saves:
            button = Gtk.Button(label=save)
            button.connect("clicked", self._launch_game, save)
            button.get_style_context().add_class("buttons")
            button.set_name(save)
            button.set_halign(Gtk.Align.CENTER)
            button.set_valign(Gtk.Align.CENTER)
            save_box.pack_start(button, False, False, 0)
             
        
        self._screen.add(box)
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
                all_saves.append(file)
        
        if len(all_saves) == 0:
            self._logger.debug("No save found")
        else:
            self._logger.debug(f"Saves found : {all_saves}")
        
        return all_saves
    
    
    def _launch_game(self, widget : Gtk.Button, save : str) -> None:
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
        