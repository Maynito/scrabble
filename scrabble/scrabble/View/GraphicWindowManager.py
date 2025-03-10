import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk

from scrabble.Model.Game import Game

from scrabble.View.i18n import _

from scrabble.View.GraphicScenes.TitleScene import title_scene
from scrabble.View.GraphicScenes.MenuScene import menu_scene
from scrabble.View.GraphicScenes.GameOptionsScene import GameOptions
from scrabble.View.GraphicScenes.PlayScene import PlayScene

class GraphicWindowManager(Gtk.Window):
    def __init__(self, on_button_clicked : callable):
        """Constructor method"""
        super().__init__(title="Scrabble-2")
        
        self._actual_rack = {}
        self._board = {}
        self._on_button_clicked = on_button_clicked
        self._game_options = GameOptions(self._on_button_clicked, self)
        self._play_game = PlayScene(self._on_button_clicked, self)
            

    def _clear_window(self):
        """ This method clears the window."""
        for child in self.get_children():
            self.remove(child)
            
####################################################################
############################## Getters #############################
####################################################################   
            
    def get_player_list(self):
        """ This method returns the list of players.
        
        :return: The list of players
        :rtype: list[str]
        """
        return self._game_options.get_player_list()   
    
    def get_play_command(self):
        """ This method returns the played word.
        
        :return: The played word
        :rtype: str
        """
        return self._play_game.get_play_command()
      
####################################################################
############################## Scenes ##############################
####################################################################  
    
    def title_screen(self):
        """ This method displays the title screen."""
        self.add(title_scene(self._on_button_clicked))
        self.show_all()
        
    def menu_screen(self):
        """ This method displays the menu screen."""
        self._clear_window()
        self.add(menu_scene(self._on_button_clicked))
        self.show_all()

    def game_options_scene(self):
        """ This method displays the game options screen."""
        self._game_options.game_options_scene()

    def play_screen(self, game : Game):
        """ This method displays the play screen.
        
        :param game: The game
        :type game: Game
        """
        assert isinstance(game, Game), "game must be a Game"
        
        self._play_game.play_scene(game)
        

        