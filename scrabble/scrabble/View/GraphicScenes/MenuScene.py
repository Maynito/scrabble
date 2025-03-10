import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

from scrabble.View.i18n import _

def menu_scene(on_button_clicked : callable) -> Gtk.Box:
    """ This method displays the menu screen.
    
    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    :return: The menu screen
    :rtype: Gtk.Box
    """
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
    button = Gtk.Button(label=_("New Game"))
    button.connect("clicked", on_button_clicked, "newgame")
    box.pack_start(button, True, True, 0)
    
    button = Gtk.Button(label=_("Load Game"))
    button.connect("clicked", on_button_clicked, "load")
    box.pack_start(button, True, True, 0)
    
    button = Gtk.Button(label=_("About Us"))
    button.connect("clicked", on_button_clicked, "about")
    box.pack_start(button, True, True, 0)
    
    button = Gtk.Button(label=_("Options"))
    button.connect("clicked", on_button_clicked, "options")
    box.pack_start(button, True, True, 0)
    
    button = Gtk.Button(label=_("Quit"))
    button.connect("clicked", Gtk.main_quit, "quit")
    box.pack_start(button, True, True, 0)
    
    return box