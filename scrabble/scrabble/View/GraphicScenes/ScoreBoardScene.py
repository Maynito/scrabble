import gi
from gi.repository import Gtk

from scrabble.Model.Game import EndType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.Game import Game
from scrabble.View.i18n import _
from scrabble.services.Logger import Logger

gi.require_version("Gtk", "3.0")


class ScoreBoardScene:

    def __init__(self, on_button_clicked: callable, logger: Logger, game: Game, screen: Gtk.Window, game_mode):
        """Constructor method"""

        self._logger = logger
        self._on_button_clicked = on_button_clicked
        self._game = game
        self._game_mode = game_mode
        self._screen = screen

        self._logger.debug("ScoreBoardScene created")

    def display(self):
        """This method displays the score board scene."""

        self._logger.debug("Displaying the score board scene")

        window = Gtk.Grid()
        window.set_valign(Gtk.Align.CENTER)
        window.set_halign(Gtk.Align.CENTER)
        window.set_hexpand(True)
        window.set_vexpand(True)
        window.set_name("score_board")
        self._screen.add(window)

        button = Gtk.Button(label=_("Main menu"))
        button.set_valign(Gtk.Align.START)
        button.set_halign(Gtk.Align.START)
        button.connect("clicked", self._on_button_clicked, "menu")
        button.get_style_context().add_class("buttons")
        window.attach(button, 0, 0, 1, 1)
        
        button = Gtk.Button(label=_("Restart the game"))
        button.set_valign(Gtk.Align.START)
        button.set_halign(Gtk.Align.START)
        button.connect("clicked", self._on_restart_clicked)
        button.get_style_context().add_class("buttons")
        window.attach(button, 0, 1, 1, 1)
        
        
        score_board_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        window.attach(score_board_box, 0, 2, 2, 2)

        label = Gtk.Label(label=_("Score Board"))
        label.set_name("score_board_label")
        label.set_valign(Gtk.Align.CENTER)
        label.set_halign(Gtk.Align.CENTER)
        score_board_box.pack_start(label, True, True, 0)
        
        game_mode_txt = _("Game Mode: ")
        if self._game_mode == GameModeType.CLASSIC:
                game_mode_txt += _("Classic")
        elif self._game_mode == GameModeType.SUPER:
                game_mode_txt += _("Super")
        
        label = Gtk.Label(label=game_mode_txt)
        label.set_valign(Gtk.Align.CENTER)
        label.set_halign(Gtk.Align.CENTER)
        score_board_box.pack_start(label, True, True, 0)

        end_txt = _("Game end by ")
        match self._game.get_end():
            case EndType.FINAL_PLAY:
                end_txt += _("Final Play")
            case EndType.REFUSAL_TO_PLAY:
                end_txt += _("Refusal to Play")
            case EndType.BLOCKING:
                end_txt += _("Blocking")
            case EndType.FORFEIT:
                end_txt += _("Forfeit")
            case EndType.NO_MORE_TIME:
                end_txt += _("No More Time")
                
        end_txt += f" after {len(self._game.get_history().to_dict()['undo_stack'])} actions"

        end = Gtk.Label(label=end_txt)
        end.set_valign(Gtk.Align.CENTER)
        end.set_halign(Gtk.Align.CENTER)
        score_board_box.pack_start(end, True, True, 0)

        score_board = Gtk.Grid()
        score_board.set_name("score_board_grid")
        score_board.set_size_request(600, 400)
        score_board.set_column_spacing(10)
        score_board.set_row_spacing(10)
        score_board.set_margin_top(10)
        score_board.set_margin_bottom(10)
        score_board.set_margin_left(10)
        score_board.set_margin_right(10)
        score_board.set_column_homogeneous(True)
        score_board.set_row_homogeneous(True)
        score_board.set_border_width(10)
        score_board.set_valign(Gtk.Align.CENTER)
        score_board.set_halign(Gtk.Align.CENTER)
        score_board_box.pack_start(score_board, True, True, 0)

        label = Gtk.Label(label=_("Rank"))
        score_board.attach(label, 0, 0, 1, 1)
        label = Gtk.Label(label=_("Player"))
        score_board.attach(label, 1, 0, 1, 1)
        label = Gtk.Label(label=_("Score"))
        score_board.attach(label, 2, 0, 1, 1)
        if self._game.get_end() == EndType.FORFEIT:
            label = Gtk.Label(label=_("Surrendered"))
            score_board.attach(label, 3, 0, 1, 1)
        if self._game.is_blitz():
            label = Gtk.Label(label=_("Time"))
            score_board.attach(label, 4, 0, 1, 1)

        players = self._game.get_players()
        players.sort(key=lambda x: x.get_rank())

        for i, player in enumerate(players):
            label = Gtk.Label(label=str(player.get_rank()))
            label.get_style_context().add_class(
                f"player-{player.get_id() + 1}-history")
            score_board.attach(label, 0, i + 2, 1, 1)
            
            label = Gtk.Label(label=player.get_name())
            label.get_style_context().add_class(
                f"player-{player.get_id() + 1}-history")
            score_board.attach(label, 1, i + 2, 1, 1)
            
            label = Gtk.Label(label=str(player.get_score()))
            label.get_style_context().add_class(
                f"player-{player.get_id() + 1}-history")
            score_board.attach(label, 2, i + 2, 1, 1)
            
            if self._game.get_end() == EndType.FORFEIT:
                label = Gtk.Label(label=str(player.is_surrendered()))
                label.get_style_context().add_class(
                    f"player-{player.get_id() + 1}-history")
                score_board.attach(label, 3, i + 2, 1, 1)
            if self._game.is_blitz():
                
                label = Gtk.Label(label=str(self._format_time(
                    self._game.get_clock().get_timer(player).get_remaining_time())))
                label.get_style_context().add_class(
                    f"player-{player.get_id() + 1}-history")
                score_board.attach(label, 4, i + 2, 1, 1)

        self._screen.show_all()

    def _format_time(self, ms: int) -> str:
        """This method formats the time

        :param time: The time in milliseconds
        :type time: int
        :return: The time formatted
        :rtype: str
        """

        assert isinstance(ms, int), "time must be an int"

        total_seconds = ms // 1000
        milliseconds = ms % 1000
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        # self._logger.debug(f"Time formatted : {hours:02}:{minutes:02}:{seconds:02}.{milliseconds:03}")

        if hours >= 1:
            return f"{hours:02}:{minutes:02}:{seconds:02}"
        elif minutes >= 1:
            return f"{minutes:02}:{seconds:02}"
        else:
            return f"{seconds}.{milliseconds:03}"
        
        
    def _on_restart_clicked(self, widget):
        """This method is called when the restart button is clicked
        
        :param widget: The widget that was clicked
        :type widget: Gtk.Widget
        """
        
        self._on_button_clicked(widget, "Quit game")
        self._on_button_clicked(widget, "start_game")
        
        self._logger.debug("Restart button clicked")
