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
    box = Gtk.Grid()
    box.set_name("menu")
    box.set_halign(Gtk.Align.CENTER)
    box.set_valign(Gtk.Align.CENTER)
    
    box.set_row_spacing(10)
    box.set_column_spacing(10)
    
    
    main_menu = Gtk.Label(label=_("Main Menu"))
    main_menu.set_name("main-menu")
    box.attach(main_menu, 1, 1, 1, 1)

                
    button = Gtk.Button(label=_("New Game"))
    button.connect("clicked", on_button_clicked, "newgame")
    button.get_style_context().add_class("buttons")
    button.set_halign(Gtk.Align.END)
    box.attach(button, 1, 0, 1, 1)
    
    button = Gtk.Button(label=_("Load Game"))
    button.connect("clicked", on_button_clicked, "load")
    button.get_style_context().add_class("buttons")
    button.set_valign(Gtk.Align.START)
    box.attach(button, 2, 1, 1, 1)
    
    button = Gtk.Button(label=_("About Us"))
    button.connect("clicked", on_button_clicked, "about")
    button.get_style_context().add_class("buttons")
    button.set_valign(Gtk.Align.START)
    box.attach(button, 0, 1, 1, 1)
    
    button = Gtk.Button(label=_("Options"))
    button.connect("clicked", on_button_clicked, "options")
    button.get_style_context().add_class("buttons")
    button.set_valign(Gtk.Align.END)
    box.attach(button, 2, 1, 1, 1)
    
    button = Gtk.Button(label=_("Quit"))
    button.connect("clicked", Gtk.main_quit, "quit")
    button.get_style_context().add_class("buttons")
    box.attach(button, 0, 2, 1, 1)
    
    return box