import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk
from gi.repository import GLib
from random import shuffle
from time import sleep
import os

from scrabble.Model.Game import Game
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Letter import Letter

from scrabble.View.i18n import _, LANGUAGES
from scrabble.View.GraphicViewConst import *

from scrabble.services.Logger import Logger


class ScoreBoardScene:
    
    def __init__(self, on_button_clicked: callable, logger: Logger, game : Game, screen : Gtk.Window):
        """Constructor method"""
        
        self._logger = logger
        self._on_button_clicked = on_button_clicked
        self._game = game
        self._screen = screen
        
        self._logger.debug("ScoreBoardScene created")
        
        
    def display(self):
        """This method displays the score board scene."""
        
        # TODO : Implement the display of the score board scene
        
        self._logger.debug("Displaying the score board scene")
        
        box = Gtk.Grid()
        
        button = Gtk.Button(label=_("Back"))
        button.connect("clicked", self._on_button_clicked, "menu")
        button.get_style_context().add_class("buttons")
        box.attach(button, 0, 0, 1, 1)
            
        label = Gtk.Label(label=_("Score Board"))
        box.attach(label, 0, 1, 1, 1)
        
        players = self._game.get_players()
        players.sort(key=lambda x: x.get_score(), reverse=True)
        
        for i, player in enumerate(players):
            label = Gtk.Label(label=player.get_name() + " : " + str(player.get_score()))
            box.attach(label, 0, i + 2, 1, 1)
            
        self._screen.add(box)
        self._screen.show_all()
        
        