import gi
from gi.repository import Gtk
from gi.repository import GLib


from scrabble.View.i18n import _, change_language
from scrabble.services.Logger import Logger

gi.require_version("Gtk", "3.0")


class MenuOptionsScene:
    """This class represents the menu options scene.

    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    :param screen: The screen to display
    :type screen: Gtk.Window
    :param logger: The logger
    :type logger: Logger
    """

    def __init__(self, on_button_clicked: callable, screen: Gtk.Window, logger: Logger):
        """Constructor method"""
        
        assert isinstance(screen, Gtk.Window), "screen must be a Gtk.Window"
        
        self._on_button_clicked = on_button_clicked
        self._screen = screen
        self._logger = logger
        self._lang = "en"
        
        self._logger.debug("MenuOptionsScene created")

    def _clear_window(self):
        """ This method clears the window."""
        
        for child in self._screen.get_children():
            self._screen.remove(child)

    ####################################################################
    ############################### Scene ##############################
    ####################################################################

    def display(self):
        """ This method displays the scene."""
        
        self._clear_window()
        
        box = Gtk.Grid()
        
        if box.get_parent() is not None:
            box.get_parent().remove(box)
        
        self._screen.add(box)

        button = Gtk.Button(label=_("Back"))
        box.attach(button, 0, 0, 1, 1)
        button.get_style_context().add_class("buttons")
        button.connect("clicked", self._on_button_clicked, "menu")

        option_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        box.attach(option_box, 1, 1, 2, 1)
        option_box.set_valign(Gtk.Align.CENTER)
        option_box.set_halign(Gtk.Align.CENTER)
        option_box.set_vexpand(True)
        option_box.set_hexpand(True)

        lang_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        option_box.pack_start(lang_box, True, True, 0)

        lang_label = Gtk.Label(label=_("Language"))
        lang_box.pack_start(lang_label, True, True, 0)
        lang_label.set_halign(Gtk.Align.START)
        lang_label.set_valign(Gtk.Align.CENTER)

        lang_selector = Gtk.ComboBoxText()
        lang_box.pack_start(lang_selector, True, True, 0)
        lang_selector.append_text(_("English"))
        lang_selector.append_text(_("French"))
        lang_selector.append_text(_("Spanish"))
        if self._lang == "en":
            lang_selector.set_active(0)
        elif self._lang == "fr":
            lang_selector.set_active(1)
        elif self._lang == "es":
            lang_selector.set_active(2)
        lang_selector.connect("changed", self._modify_lang)
        lang_selector.set_valign(Gtk.Align.CENTER)
        lang_selector.set_halign(Gtk.Align.START)

        self._screen.show_all()
        self._screen.queue_draw()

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
        elif lang == _("French"):
            self._lang = "fr"
        elif lang == _("Spanish"):
            self._lang = "es"
            
        change_language(self._lang)
        
        GLib.idle_add(self.display)  

        self._logger.debug("UI language changed to " + self._lang)
