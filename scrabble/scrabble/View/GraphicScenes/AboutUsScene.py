import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

from scrabble.View.i18n import _

def about_us_scene(on_button_clicked : callable) -> Gtk.Box:
    """ This method displays the about us screen.
        
    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    """
    
    # TODO : Implement the display of the about us screen
        
    box = Gtk.Grid()
        
    button = Gtk.Button(label=_("Back"))
    button.connect("clicked", on_button_clicked, "menu")
    box.attach(button, 0, 0, 1, 1)
        
    return box