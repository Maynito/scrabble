import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

from scrabble.View.i18n import _, change_language

from scrabble.Model.GameMode.GameModeType import GameModeType

from scrabble.services.Logger import Logger

class MenuOptionsScene:
    """This class represents the menu options scene.
    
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
        self._logger.debug("MenuOptionsScene created")
        
        self._fullscreen = False
        self._lang = "en"
        
        
    def _clear_window(self):
        """ This method clears the window."""
        for child in self._screen.get_children():
            self._screen.remove(child)
            
####################################################################
############################### Getter #############################
#################################################################### 

####################################################################
############################### Scene ##############################
#################################################################### 

    def display(self):
        """ This method displays the scene."""
        
        self._clear_window()
        box = Gtk.Grid()
        
        button = Gtk.Button(label=_("Back"))
        button.connect("clicked", self._on_button_clicked, "menu")
        box.attach(button, 0, 0, 1, 1)
        
        lang_selector = Gtk.ComboBoxText()
        lang_selector.append_text(_("English"))
        lang_selector.append_text(_("French"))
        if self._lang == "en":
            lang_selector.set_active(0)
        else:
            lang_selector.set_active(1)
        lang_selector.connect("changed", self._modify_lang)
        box.attach(lang_selector, 1, 0, 1, 1)
        
        fullscreen_check = Gtk.CheckButton(label=_("Fullscreen"))
        fullscreen_check.set_active(self._fullscreen)
        fullscreen_check.connect("toggled", self._check_fullscreen)
        box.attach(fullscreen_check, 1, 1, 1, 1)
        
        self._screen.add(box)
        self._screen.show_all()
        

####################################################################
############################# Functions ############################
#################################################################### 

    def _modify_lang(self, widget):
        """ This method modifies the language.
        
        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """
        
        assert isinstance(widget, Gtk.ComboBoxText), "widget must be a Gtk.ComboBoxText"
        
        lang = widget.get_active_text()
        if lang == _("English"):
            self._lang = "en"
        else:
            self._lang = "fr"
            
        # self.display()
        change_language(self._lang)
            
        self._logger.debug("UI language changed to " + self._lang)
        
    def _check_fullscreen(self, widget):
        """ This method checks the fullscreen.
        
        :param widget: The widget clicked
        :type widget: Gtk.Widget
        """
        
        assert isinstance(widget, Gtk.CheckButton), "widget must be a Gtk.CheckButton"
        
        self._fullscreen = widget.get_active()
        if self._fullscreen:
            self._screen.fullscreen()
        else:
            self._screen.unfullscreen()
        self._logger.debug("Fullscreen checked")