import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from gi.repository import Gdk
import os

from scrabble.Model.Game import Game

from scrabble.View.i18n import _

from scrabble.View.GraphicScenes.TitleScene import title_scene
from scrabble.View.GraphicScenes.MenuScene import menu_scene
from scrabble.View.GraphicScenes.GameOptionsScene import GameOptions
from scrabble.View.GraphicScenes.PlayScene import PlayScene
from scrabble.View.GraphicScenes.MenuOptionsScene import MenuOptionsScene
from scrabble.View.GraphicScenes.AboutUsScene import about_us_scene
from scrabble.View.GraphicScenes.ScoreBoardScene import ScoreBoardScene
from scrabble.View.GraphicScenes.LoadGameScene import LoadGameScene

from scrabble.services.Logger import Logger

class GraphicWindowManager(Gtk.Window):
    """This class represents the graphic window manager.
    
    :param on_button_clicked: The function to call when a button is clicked
    :type on_button_clicked: callable
    :param logger: The logger
    :type logger: Logger
    """
    
    def __init__(self, on_button_clicked : callable, logger: Logger):
        """Constructor method"""
        super().__init__(title="Scrabble-2")

        Gtk.Settings.get_default().set_property("gtk-theme-name", "BlackMATE")
        
        self._logger = logger
        self._logger.debug("GraphicWindowManager created")
        
        self._actual_rack = {}
        self._board = {}
        self._on_button_clicked = on_button_clicked
        self._game_options = GameOptions(self._on_button_clicked, self, self._logger)
        self._play_game = PlayScene(self._on_button_clicked, self, self._logger)
        self._menu_options = MenuOptionsScene(self._on_button_clicked, self, self._logger)
        self._loader = LoadGameScene(self._on_button_clicked, self, self._logger)

    def _clear_window(self):
        """ This method clears the window."""
        for child in self.get_children():
            self.remove(child)
            
    def apply_css(self):
        """ This method applies the css."""
        
        provider = Gtk.CssProvider()
        
        css = b"""""" 
        
        for root, dirs, files in os.walk("scrabble/View/"):
            for file in files:
                if file.endswith(".css"):
                    with open(os.path.join(root, file), "rb") as f:
                        css += f.read()
                        
        
        provider.load_from_data(css)
        Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_USER)
            
####################################################################
############################## Getters #############################
####################################################################   
            
    def get_player_list(self):
        """ This method returns the list of players.
        
        :return: The list of players
        :rtype: list[str]
        """
        return self._game_options.get_player_list()   
    
    def get_ia_list(self):
        """ This method returns the list of IA players.
        
        :return: The list of IA players
        :rtype: list[str]
        """
        return self._game_options.get_ia_list()
    
    def get_ai_options(self):
        """ This method returns the AI options.
        
        :return: The AI options
        :rtype: list[str]
        """
        return self._game_options.get_ai_options()
    
    def get_lang(self):
        """ This method returns the language.
        
        :return: The language
        :rtype: str
        """
        return self._game_options.get_lang()
    
    def get_game_mode(self):
        """ This method returns the game mode.
        
        :return: The game mode
        :rtype: GameModeType
        """
        return self._game_options.get_game_mode()
    
    def get_play_command(self):
        """ This method returns the played word.
        
        :return: The played word
        :rtype: WordPlacement
        """
        return self._play_game.get_play_command()
    
    def get_trade_letters(self):
        """ This method returns the traded letters.
        
        :return: The traded letters
        :rtype: list[str]
        """
        is_activate, letters = self._play_game.get_trade_letters()
        if is_activate:
            self._play_game.switch_trade_letter()
            return [letter[1] for letter in letters]
        else :
            self._play_game.switch_trade_letter()
            return []
        
    def get_blitz_times(self):
        """ This method returns the blitz time.
        
        :return: The blitz time
        :rtype: int
        """
        return self._game_options.get_blitz_times()
    
    def get_is_blitz(self):
        """ This method returns whether the game is in blitz mode.
        
        :return: Whether the game is in blitz mode
        :rtype: bool
        """
        return self._game_options.get_blitz_bool()

    def get_undo_redo(self):
        """ This method returns whether the undo/redo is activated.
        
        :return: Whether the undo/redo is activated
        :rtype: bool
        """
        return self._game_options.get_undo_redo_bool()
    
    def get_save_name(self):
        """ This method returns the save name.
        
        :return: The save name
        :rtype: str
        """
        return self._play_game.get_save_name()
    
    def get_load_path(self):
        """ This method returns the save path.
        
        :return: The save path
        :rtype: str
        """
        return self._loader.get_load_path()
    
    def get_bag_data_bool(self):
        """ This method returns whether the bag data is activated.
        
        :return: Whether the bag data is activated
        :rtype: bool
        """
        return self._game_options.get_bag_data_bool()
    
    def get_player_new_name(self):
        """ This method returns the player name.
        
        :return: The player name
        :rtype: tuple[int, str]
        """
        return self._play_game.get_player_new_name()
    
    
####################################################################
############################## Setters #############################
####################################################################


    def change_feedback(self, feedback):
        """ This method changes the feedback.
        
        :param feedback: The feedback
        :type feedback: str
        """
        self._play_game.change_feedback(feedback)
      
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
        self._game_options.display()

    def play_screen(self, game : Game, game_mode, undo_redo : bool, bag_data : bool):
        """ This method displays the play screen.
        
        :param game: The game
        :type game: Game
        """
        assert isinstance(game, Game), "game must be a Game"
        
        self._play_game.display(game=game, game_mode=game_mode, undo_redo=undo_redo, bag_data=bag_data)
        
    def menu_options_screen(self):
        """ This method displays the menu options screen."""
        self._menu_options.display()
        
    def about_us_screen(self):
        """ This method displays the about us screen."""
        self._clear_window()
        self.add(about_us_scene(self._on_button_clicked))
        self.show_all()
        
    def score_board_scene(self, game : Game):
        """ This method displays the score board scene.
        
        :param game: The game
        :type game: Game
        """
        
        assert isinstance(game, Game), "game must be a Game"
        
        self._clear_window()
        score_board_scene = ScoreBoardScene(self._on_button_clicked, self._logger, game, self)
        score_board_scene.display()
        
    def load_game_scene(self):
        """ This method displays the load game scene."""
        self._loader.display()
        