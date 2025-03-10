import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

from scrabble.View.i18n import _

def title_scene(on_button_clicked : callable) -> Gtk.Box:
    """ This method displays the title screen.
        
    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    """
        
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
    button = Gtk.Button(label=_("Welcome to the Scrabble game!"))
    button.connect("clicked", on_button_clicked, "menu")
    box.pack_start(button, True, True, 0)
        
    return box
