from abc import ABC, abstractmethod
import os
from copy import deepcopy
import scrabble.services.scrabble_pattern_infinite_extended as spie

from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.AI.Ai_random import RandomAI
from scrabble.Model.AI.Ai_tactical import TacticalAI
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Game import Game
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.Board import Board
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.History import History

from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.Direction import Direction

from scrabble.Communication.Request.StartGame import StartGame

from scrabble.Model.Clock import Clock


class GameMode(ABC):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self, options: dict[str, any] = None):
        """Constructor method"""
        # assert self.__class__ != GameMode, "You cannot create an instance of GameMode"
        assert options is None or isinstance(options, dict), "options must be a dictionary"
        self._options = options

    @abstractmethod
    def get_type(self) -> GameModeType:
        """This method returns the type of the game mode.

        :return: The type of the game mode
        :rtype: GameModeType
        """
        assert False, "Abstract method, you need to implement it in the child class"

    def init_game(self, start_game: StartGame) -> Game | ControllerException:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game or a ControllerException if the game cannot be initialized
        :rtype: Game | ControllerException
        """

        assert isinstance(start_game, StartGame), "start_game must be a StartGame object"

        # Get the language of the game
        lang = start_game.get_game_language()

        if not lang in ['en', 'fr']:
            return ControllerException(ExceptionCode.INVALID_LANGUAGE, None)

        # Generate all the letters for the bag
        letters = self._get_letters_to_draw(lang)

        # Generate the bag of letters
        bag = BagOfLetters(letters)

        history = History()

        # Generate the players
        if start_game.get_nb_players() < 1 or start_game.get_nb_players() > 4:
            return ControllerException(ExceptionCode.INVALID_NUMBER_OF_PLAYERS, None)
        players = []

        def _is_ai(index: int) -> bool:
            return (index+1) in start_game.get_player_ai()

        ai_count = 0
        for i in range(start_game.get_nb_players()):
            _id = i
            name = ""
            ai = None

            if _is_ai(i):
                ai_modes = start_game.get_ai_modes()
                ai_mode = ai_modes[ai_count][0]
                if ai_mode == AiType.RANDOM:
                    ai = RandomAI(ai_modes[ai_count][1], self)
                elif ai_mode == AiType.TACTICAL:
                    try:
                        ai = TacticalAI(ai_modes[ai_count][1], self)
                    except:
                        return ControllerException(ExceptionCode.AI_INVALID_PARAM, None)
                name = ai.get_name()
                ai_count += 1
            else:
                name = "Player_" + str(i) if len(start_game.get_player_names()) <= (i - ai_count) else start_game.get_player_names()[i - ai_count]

            rack = Rack(bag.draw(7))
            players.append(Player(_id, name, rack, ai=ai))

        # Generate the board

        board_str = spie.get_scrabble_board(15)

        def _get_tile_from_board_str(i, j) -> Tile:
            if board_str[i][j] == '--':
                return Tile()
            else:
                str = board_str[i][j]

                coef = str[:-1] # remove the last character (L or W)
                # convert the string to int
                coef = int(coef)

                if str[-1] == 'L':
                    return Tile(letter_multiplier=coef)
                elif str[-1] == 'W':
                    return Tile(word_multiplier=coef)
                else:
                    assert False, "scrabble pattern infinite extended error"



        board = Board(15, 15)
        for i in range(15):
            for j in range(15):
                board.set_tile(i, j, _get_tile_from_board_str(i, j))


        try:
            dictionary = Dictionary(lang=lang, path=start_game.get_dictionary_path())
        except:
            return ControllerException(ExceptionCode.DICTIONARY_NOT_FOUND, None)

        # blitz mode
        clock = None
        if start_game.is_blitz():

            times = start_game.get_blitz_time()

            need_to_fill = len(players) - len(times) # fill default time 1800
            if need_to_fill > 0:
                times += [1800] * need_to_fill
            if need_to_fill < 0:
                times = times[:len(players)]

            clock = Clock(times, players)

        game = Game(board=board, players=players, bag=bag, dictionary=dictionary, history=history, clock=clock)

        return game

    def _get_letters_to_draw(self, lang: str) -> list[Letter]:
        """This method returns the letters to draw.

        :param lang: The language
        :type lang: str
        :return: The letters to draw
        :rtype: list[Letter]
        """

        assert lang in ['en', 'fr'], "lang must be 'en' or 'fr'"

        letters = []
        SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
        SCRABBLE_PATH = os.path.dirname(os.path.dirname(SCRIPT_PATH))
        RESOURCES_PATH = os.path.join(SCRABBLE_PATH, "resources")
        BAGS_PATH = os.path.join(RESOURCES_PATH, "bags", "classic")

        file_path = os.path.join(BAGS_PATH, lang + ".txt")

        with open(file_path, 'r') as file:
            for line in file:
                value, letter, nb = line.split()
                for i in range(int(nb)):
                    _letter = None
                    if str(letter) == "Joker":
                        _letter = Letter(blank=True)
                    else:
                        _letter = Letter(str(letter), int(value))
                    letters.append(_letter)

        return letters

    def is_action_valid(self, action: Action, game: Game) -> bool | ControllerException:
        """This method checks if an action is valid. Otherwise, it returns a ControllerException.

        :param action: The action to check
        :type action: Action
        :param game: The game
        :type game: Game
        :return: True if the action is valid, otherwise a ControllerException
        :rtype: bool | ControllerException
        """
        assert isinstance(action, Action), "action must be an Action object"
        assert isinstance(game, Game), "game must be a Game object"

        assert game.get_current_player().is_surrendered() == False, "Current player is surrendered ???"

        if action.get_action_type() == ActionType.WORD_PLACEMENT:
            return self._is_word_placement_valid(action.get_action_data(), game)
        if action.get_action_type() == ActionType.TRADE_LETTERS:
            return self._is_trade_letters_valid(action.get_action_data(), game)
        if action.get_action_type() == ActionType.PASS:
            return True
        if action.get_action_type() == ActionType.SURRENDER:
            return True

        assert False, "Other action ???"

    def apply_action(self, action: Action, game: Game, elapsed_time: int = 0) -> None:
        """This method applies an action to the game.

        :param action: The action to apply
        :type action: Action
        :param game: The game
        :type game: Game
        :param elapsed_time: The elapsed time in milliseconds (default: 0)
        :type elapsed_time: int
        :return: None
        """

        assert isinstance(action, Action), "action must be an Action object"
        assert isinstance(game, Game), "game must be a Game object"

        if action.get_action_type() == ActionType.WORD_PLACEMENT:
            self._apply_word_placement(action.get_action_data(), game, elapsed_time=elapsed_time)
            return
        if action.get_action_type() == ActionType.TRADE_LETTERS:
            self._apply_trade_letters(action.get_action_data(), game, elapsed_time=elapsed_time)
            return
        if action.get_action_type() == ActionType.PASS:
            self._apply_pass(game, elapsed_time=elapsed_time)
            return
        if action.get_action_type() == ActionType.SURRENDER:
            self._apply_surrender(game, elapsed_time=elapsed_time)
            return

        assert False, "Other action ???"

    def get_next_player(self, game: Game) -> Player:
        """This method returns the next player.

        :param game: The game
        :type game: Game
        :return: The next player
        :rtype: Player
        """
        assert isinstance(game, Game), "game must be a Game object"

        all_players_surrendered = True
        for player in game.get_players():
            if not player.is_surrendered():
                all_players_surrendered = False
                break

        assert not all_players_surrendered, "All players surrendered"

        current_player = game.get_current_player()
        players = game.get_players()
        index = players.index(current_player)

        index = (index + 1) % len(players)

        # check if next player surrendered
        inf_index = index
        while not self._can_play(game, players[index]):
            index = (index + 1) % len(players)
            if index == inf_index:
                assert False, "Infinite loop"

        return players[index]


    def get_score(self, game: Game, action: Action) -> (bool, int):
        """
        This method returns if the action is valid and the score of the action.
        (mainly for the AI)

        :param game: The game
        :type game: Game
        :param action: The action
        :type action: Action

        :return: True if the action is valid, False otherwise
        :rtype: (bool, int)

        """
        assert isinstance(game, Game), "game must be a Game object"
        assert isinstance(action, Action), "action must be an Action object"

        if action.get_action_type() == ActionType.WORD_PLACEMENT:

            word_placement = action.get_action_data()

            if not self._is_word_placement_valid(word_placement, game):
                return False, 0

            coord_filled = []
            for index in word_placement.get_letter_index():
                if word_placement.get_direction() == Direction.HORIZONTAL:
                    coord_filled.append((word_placement.get_x() + index, word_placement.get_y()))
                else:
                    coord_filled.append((word_placement.get_x(), word_placement.get_y() + index))


            # put the letter on the board
            for i in range(len(word_placement.get_letter_index())):
                x, y = coord_filled[i]
                game.get_board().fill_tile(x, y, word_placement.get_word()[index])


            return True, self._get_entire_score_word(word_placement, game, coord_filled)

        if action.get_action_type() == ActionType.TRADE_LETTERS:
            return True, 0
        if action.get_action_type() == ActionType.PASS:
            return True, 0
        if action.get_action_type() == ActionType.SURRENDER:
            return True, 0

        assert False, "Other action ???"


    def _can_play(self, game: Game, player: Player) -> bool:
        """This method checks if a player can play.

        :param game: The game
        :type game: Game
        :param player: The player
        :type player: Player
        :return: True if the player can play, False otherwise
        :rtype: bool
        """
        assert isinstance(game, Game), "game must be a Game object"
        assert isinstance(player, Player), "player must be a Player object"

        if player.is_surrendered():
            return False

        if game.is_blitz():
            if game.get_clock().get_timer(player).is_finished():
                return False

        return True

    def is_game_over(self, game: Game) -> EndType:
        """This method checks if the game is over.

        :param game: The game
        :type game: Game
        :return: The end type
        :rtype: EndType
        """
        assert isinstance(game, Game), "game must be a Game object"

        # CHECK END BY FORFEIT
        if len(game.get_players()) > 1:
            nb_surrendered = 0
            for player in game.get_players():
                if player.is_surrendered():
                    nb_surrendered += 1
            if nb_surrendered == len(game.get_players()) - 1:
                return EndType.FORFEIT

        # CHECK END BY NO_MORE_TIME
        if game.is_blitz():
            if all(game.get_clock().get_timer(player).is_finished() for player in game.get_players()):
                return EndType.NO_MORE_TIME

        # CHECK END BY FINAL PLAY
        if any(player.get_rack().is_empty() for player in game.get_players()) and len(game.get_bag()) == 0:
            return EndType.FINAL_PLAY

        # CHECK END BY BLOCKING
        if len(game.get_bag()) < 7:
            ret = True
            for player in game.get_players():
                if self._can_play(game, player) and player.get_nb_skips() < 1:
                    ret = False
                    break
            if ret:
                return EndType.BLOCKING

        # CHECK END BY REFUSAL TO PLAY
        if len(game.get_bag()) >= 7:
            ret = True
            for player in game.get_players():
                if self._can_play(game, player) and player.get_nb_skips() < 3:
                    ret = False
                    break
            if ret:
                return EndType.REFUSAL_TO_PLAY

        return EndType.NOT_ENDED

    def end_game(self, game: Game, end_type: EndType) -> None:
        """This method ends the game.

        :param game: The game
        :type game: Game
        :param end_type: The end type
        :type end_type: EndType
        :return: None
        """
        assert isinstance(game, Game), "game must be a Game object"
        assert isinstance(end_type, EndType), "end_type must be an EndType object"

        players = game.get_players()

        game.set_end(end_type)

        if end_type != EndType.NOT_ENDED:
            for player in players:
                for letter in player.get_rack().get_letters():
                    player.set_score(player.get_score() - letter.get_value())

            if end_type == EndType.FINAL_PLAY:
                last_player = game.get_current_player()
                for player in players:
                    if player != last_player:
                        for letter in player.get_rack().get_letters():
                            last_player.set_score(last_player.get_score() + letter.get_value())

            sorted_players = sorted(players, key=lambda x: x.get_score(), reverse=True)
            rank = 1

            for _rank, player in enumerate(sorted_players):
                if not player.is_surrendered():
                    if _rank > 0 and player.get_score() == sorted_players[_rank - 1].get_score():
                        player.set_rank(sorted_players[_rank - 1].get_rank())
                    else:
                        player.set_rank(rank)
                        rank += 1

        return None

    def _apply_word_placement(self, action: WordPlacement, game: Game, elapsed_time: int = 0) -> None:
        """This method applies a word placement to the game and add the score to the player.

        :param action: The word placement
        :type action: WordPlacement
        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"

        # Get the player
        player = game.get_current_player()
        # Get the word with letter blank set at true letter
        word = action.get_word()

        # create a copy of the word with blank letter set at ""
        word_clear = word.copy()
        for i in range(len(word_clear)):
            if word_clear[i].is_blank():
                word_clear[i] = Letter(value=word_clear[i].get_value(), blank=True)
        
        # Get the coord of the word
        x = action.get_x()
        y = action.get_y()
        # Get the direction of the word
        direction = action.get_direction()

        coord_filled = []

        ### Apply the word to the board
        inc = {Direction.HORIZONTAL: (1, 0), Direction.VERTICAL: (0, 1)}

        for i in range(len(word)):
            x_i = x + i * inc[direction][0]
            y_i = y + i * inc[direction][1]
            if game.get_board().get_tile(x_i, y_i).is_empty():
                if word_clear[i] in player.get_rack():
                    game.get_board().fill_tile(x_i, y_i, word[i])
                    player.get_rack().remove(word_clear[i])
                    coord_filled.append((x_i, y_i))
                else:
                    assert False, "Letter not in rack, is_action_valid wrong ?"
            else:
                if game.get_board().get_tile(x_i, y_i).get_letter() != word[i]:
                    assert False, "Letter not the same as the one on the board, is_action_valid wrong ?"

        ### update the score of the player
        score = self._get_entire_score_word(action, game, coord_filled)
        player.add_score(score)

        ### Update the rack of the player
        number_to_draw = min(len(game.get_bag()), len(coord_filled))
        drawn_letters = []
        if number_to_draw > 0:
            drawn_letters = game.get_bag().draw(number_to_draw)
            for letter in drawn_letters:
                player.get_rack().add(letter)

        # Update the history
        game.get_history().add_word_placement(game.get_current_player(), action, drawn_letters, elapsed_time, score)

        return None

    def _apply_trade_letters(self, action: TradeLetters, game: Game, elapsed_time: int = 0) -> None:
        """This method applies a trade letters to the game.

        :param action: The trade letters
        :type action: TradeLetters
        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(action, TradeLetters), "action must be a TradeLetters object"
        assert isinstance(game, Game), "game must be a Game object"

        player = game.get_current_player()

        letters_to_trade = action.get_letters()

        letters_draw = game.get_bag().draw(len(letters_to_trade))

        for letter in letters_to_trade:
            player.get_rack().remove(letter)
            game.get_bag().add(letter)

        for letter in letters_draw:
            player.get_rack().add(letter)

        # Update the history
        game.get_history().add_trade_letters(game.get_current_player(), action, letters_draw, elapsed_time)

        return None

    def _apply_pass(self, game: Game, elapsed_time: int = 0) -> None:
        """This method applies a pass to the game.

        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(game, Game), "game must be a Game object"

        player = game.get_current_player()

        player.add_nb_skips()

        # Update the history
        game.get_history().add_pass(game.get_current_player(), elapsed_time)

        return None

    def _apply_surrender(self, game: Game, elapsed_time: int = 0) -> None:
        """This method applies a surrender to the player and set the rank of the player to the total number of player minus the number of players that surrendered.

        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(game, Game), "game must be a Game object"

        player = game.get_current_player()

        nb_surrendered = 0

        for p in game.get_players():
            if p.is_surrendered():
                nb_surrendered += 1

        player.set_rank(len(game.get_players()) - nb_surrendered)

        player.set_surrendered(True)

        # Update the history
        game.get_history().add_surrender(game.get_current_player(), elapsed_time)

        return None

    def _is_trade_letters_valid(self, action: TradeLetters, game: Game) -> bool | ControllerException:
        """This method checks a trade letters is valid. Otherwise, it returns a ControllerException.

        :param action: The trade letters
        :type action: TradeLetters
        :param game: The game
        :type game: Game
        :return: True if the trade letters is valid, otherwise a ControllerException
        :rtype: bool | ControllerException
        """
        assert isinstance(action, TradeLetters), "action must be a TradeLetters object"
        assert isinstance(game, Game), "game must be a Game object"

        # Check if the bag has enough letters (7)
        if len(game.get_bag()) < 7:
            return ControllerException(ExceptionCode.BAG_TOO_SMALL, None)

        rack_letters =  game.get_current_player().get_rack().get_letters().copy()

        # Check if the player has the letters in his rack
        def has_letter(letter: Letter, rack_letters: list[Letter]) -> Letter | None:
            for rack_letter in rack_letters:
                if rack_letter == letter:
                    return rack_letter
            return None

        missing_letters = []

        for letter in action.get_letters():
            letter_in_rack = has_letter(letter, rack_letters)
            if letter_in_rack:
                rack_letters.remove(letter_in_rack)
            else:
                missing_letters.append(letter)

        if len(missing_letters) > 0:
            return ControllerException(ExceptionCode.LETTER_NOT_IN_RACK, missing_letters)

        return True

    def _is_word_placement_valid(self, action: WordPlacement, game: Game) -> bool | ControllerException:
        """This method checks a word placement is valid. Otherwise, it returns a ControllerException.

        :param action: The placement to check
        :type action: WordPlacement
        :param game: The game
        :type game: Game
        :return: True if the placement is valid, otherwise a ControllerException
        :rtype: bool | ControllerException
        """
        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"
        assert game.get_board().is_init(), "The board need to be initialized"

        # TODO : ControllerException
        
        # TODO : check first word 

        # Check position of the word in the board
        if game.get_board().is_blank() :
            # start <= 7 <= end for HORIZONTAL or VERTICAL
            if action.get_x() < 7 < action.get_x() + len(action.get_word()) and action.get_direction() == Direction.VERTICAL:
                return False
            if action.get_y() < 7 < action.get_y() + len(action.get_word()) and action.get_direction() == Direction.HORIZONTAL:
                return False

        if action.get_x() < 0 or action.get_y() < 0:
            return False
        if action.get_x() >= game.get_board().get_width() or action.get_y() >= game.get_board().get_height():
            return False
        if action.get_x() + len(
                action.get_word()) > game.get_board().get_width() and action.get_direction() == Direction.HORIZONTAL:
            return False
        if action.get_y() + len(
                action.get_word()) > game.get_board().get_height() and action.get_direction() == Direction.VERTICAL:
            return False

        # Get the dictionary of the game
        dictionary = game.get_dictionary()

        # Check in first if the word we want to put is valid
        if not dictionary.is_word_in(action.get_word_str().lower()):
            return False

        # Create the new board with the word
        new_board = self._get_board_with_word(action, game.get_board())
        # Get all other words created by the placement
        other_words = self._get_coord_filled(action, game.get_board(), new_board)

        # check player rack
        cpt_blank = 0
        for coord in other_words[0]:
            letter = new_board.get_tile(coord[0], coord[1]).get_letter()
            if not letter.is_blank():
                if not letter in game.get_current_player().get_rack().get_letters():
                    return False
                if action.get_word().count(letter) > game.get_current_player().get_rack().get_letters().count(letter):
                    return False
            else:
                cpt_blank += 1
        
        if cpt_blank > game.get_current_player().get_rack().get_letters().count(Letter(blank=True)):
            return False

        if len(other_words) > 1:
            other_words = other_words[-1:]
        else :
            other_words = []

        if not other_words and not game.get_board().is_blank() :
            link = False
            for i in range(len(action.get_word())):
                if action.get_direction() == Direction.HORIZONTAL:
                    if not game.get_board().get_tile(action.get_x() + i, action.get_y()).is_empty():
                        link = True
                else:
                    if not game.get_board().get_tile(action.get_x(), action.get_y() + i).is_empty():
                        link = True
            if not link:
                return False

        # Check all the generated words if they are valid
        for word in other_words:
            word = self._list_of_coord_to_word(word, new_board)
            if not dictionary.is_word_in(word.lower()):
                return False
        return True

    def _get_entire_score_word(self, action: WordPlacement, game: Game, coord_filled: list[tuple[int, int]]) -> int:
        """This method calculate the score of a word with all the word created.

        :param action: The Action WordPlacement
        :type action: WordPlacement
        :param game: The game, with the word already placed
        :type game: Game
        :param coord_filled: The coord of the tiles just filled by the word
        :type coord_filled: list[tuple[int,int]]
        :return: the score of the word with all the word created
        :rtype: int
        """

        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"
        assert isinstance(coord_filled, list) and \
            all(isinstance(coord, tuple) for coord in coord_filled) and \
            all(len(coord) == 2 for coord in coord_filled) and \
            all(isinstance(coord[0], int) and isinstance(coord[1], int) for coord in coord_filled), \
            "coord_filled must be a list of tuple of int"


        # init the score at 50 if the player put all his letter
        # or init it at 0
        score = 50 if len(coord_filled) == 7 else 0

        # Create a tab for the first word with coords of all tiles
        word_coord_filled = []
        for i in range (len(action.get_word())) :
            word_coord_filled.append((action.get_x() + i, action.get_y()) if action.get_direction() == Direction.HORIZONTAL else (action.get_x(), action.get_y() + i))

        # Add to the global score the score of the first word
        score += self._get_one_word_score(word_coord_filled, coord_filled, game.get_board())

        # Get all generated words
        other_words = self._get_all_word_created(
            coord_filled,
            action.get_direction(),
            game.get_board()
        )


        # Check all the generated words and add there score to the global score
        for word in other_words:
            score += self._get_one_word_score(word, coord_filled, game.get_board())

        return score


    def _get_board_with_word(self, action : WordPlacement, board : Board):
        """This method create a copy of the game board with the new word in

        :param action: The Action WordPlacement
        :type action: WordPlacement
        :param board: The board to copy and fill
        :type board: Board
        :return: The board filled
        :rtype: Board
        """

        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(board, Board), 'board must be a Board object'

        # copy he board
        new_board = deepcopy(board)

        for i in range(len(action.get_word())):
            # Check if the word is in horizontal or vertical
            if action.get_direction() == Direction.HORIZONTAL:
                # Fill the tile with the letter of the word
                new_board.fill_tile(action.get_x() + i, action.get_y(), action.get_word()[i])
            else:
                # Fill the tile with the letter of the word
                new_board.fill_tile(action.get_x(), action.get_y() + i, action.get_word()[i])

        return new_board

    def _get_coord_filled(self, action: WordPlacement, board : Board, new_board : Board) -> list[list[tuple[int, int]]]:
        """This method create a list of list of the coords use to the placement

        :param action: The action
        :type action: WordPlacement
        :param board: The board of the game
        :type board: Board
        :param new_board: The board with the word in
        :type new_board: Board
        :return: the list of list of tiles
        :rtype: list[list[tuple[int, int]]]
        """

        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(board, Board), 'board must be a Board object'
        assert isinstance(new_board, Board), 'new_board must be a Board object'

        all_coords = []
        # the list of the coord of the tiles add by the word
        coord = []

        for i in range(len(action.get_word())):
            # Check if the word is in horizontal or vertical
            if action.get_direction() == Direction.HORIZONTAL:
                # Add the coord of the tile only if the tile is empty
                if board.get_tile(action.get_x() + i, action.get_y()).is_empty():
                    coord.append((action.get_x() + i, action.get_y()))
            else:
                # Add the coord of the tile only if the tile is empty
                if board.get_tile(action.get_x(), action.get_y() + i).is_empty():
                    coord.append((action.get_x(), action.get_y() + i))

        all_coords.append(coord)

        # Create the list of all word generated by the new one
        other_words = self._get_all_word_created(
            coord,
            action.get_direction(),
            new_board
        )

        # concatenate the first word with te ohter words created
        all_coords.extend(other_words)
        return all_coords

    def _get_tile_implicated(self, game: Game, coord_filled: list[list[tuple[int, int]]]):
        """This method translate a list of list of coords in a list of list of tiles

        :param game: The game
        :type game: Game
        :param coord_filled: The list of list of coords
        :type coord_filled: list[list[tuple[int, int]]]
        :return: the list of list of tile
        :rtype: list[list[Tile]]
        """

        assert isinstance(game, Game), 'game must be a Game object'
        assert isinstance(coord_filled, list) and \
            all(isinstance(word, list) and \
            all(isinstance(coord, tuple) for coord in word) for word in coord_filled), \
            'coord_list must be a list of list of coords'

        # init the tab
        all_tiles = []

        # fill the tab of tile implicated in the word placement
        for word in coord_filled :
            word_tiles = []
            for letter in word :
                word_tiles.append(game.get_board().get_tile(letter[0], letter[1]))
            all_tiles.append(word_tiles)

        return all_tiles

    def _get_all_word_created(self, coords: list[tuple[int,int]], direction: Direction, board: Board):
        """This method compile all the words created by the new word.

        :param coords: a list of tuple of the coord of the tiles add by the word
        :type coords: list[tuple]
        :param direction: The direction of the word
        :type direction: Direction
        :param board: The board
        :type board: Board
        :return: the list of words in form of list of coord
        :rtype: list[list[tuple(int,int)]]
        """

        assert isinstance(coords, list) and \
            all(isinstance(coord, tuple) for coord in coords) and \
            all(len(coord) == 2 for coord in coords) and \
            all(isinstance(coord[0], int) and isinstance(coord[1], int) for coord in coords), \
            "list_of_coord must be a list of tuple of int"

        assert isinstance(direction, Direction), "direction must be a Direction object"
        assert isinstance(board, Board), "board must be a Board object"

        # Init the list of words
        words = []
        # For all letter of the words
        for tile in coords:

            # Get the word created, if there is one
            word = self._get_adjacent_word(tile[0], tile[1], direction, board)
            if word:
                words.append(word)

        return words

    def _get_adjacent_word(self, x: int, y: int, direction: Direction, board: Board):
        """This method creat the word adjacent.

        :param x: The x position of the first letter of the word
        :type x: int
        :param y: The y position of the first letter of the word
        :type y: int
        :param direction: The direction
        :type direction: Direction
        :param board: The board
        :type board: Board
        :return: the he list of coords of the word
        :rtype: List[tuple(int,int)]
        """
        assert isinstance(x, int), "x must be an int"
        assert isinstance(y, int), "y must be an int"
        assert isinstance(direction, Direction), "direction must be a Direction object"
        assert isinstance(board, Board), "board must be a Board object"

        # Init the list of the word
        word = []
        # Get the first tile of the word
        current_tile = board.get_tile(x, y)
        # init the futur next tile
        next_tile = board.get_tile(x, y)

        # go all up or left
        while not next_tile.is_empty():

            current_tile = next_tile

            if direction == Direction.HORIZONTAL:
                y -= 1
            else:
                x -= 1

            if x < 0 or y < 0:
                break

            next_tile = board.get_tile(x, y)

        next_tile = current_tile

        # go down or right tile by tile
        # and add the letter to the word
        while not next_tile.is_empty():

            current_tile = next_tile
            if current_tile == next_tile:
                word.append((x, y))

            # Go to the next tile of the word
            if direction == Direction.HORIZONTAL:
                y += 1
            else:
                x += 1

            if x >= board.get_width() or y >= board.get_height():
                break

            next_tile = board.get_tile(x, y)

        # the word has at least one letter,
        # if it only has one letter we do not take the word into account
        word = word[1:]
        return word if len(word) > 1 else []

    def _get_one_word_score(self, list_of_coord: list[tuple[int, int]], list_coord_for_mult : list[tuple[int, int]], board: Board):
        """This method calculate the score of one word.

        :param list_of_coord: The list of coord of the word
        :type list_of_coord: list[tuple(int,int)]
        :param list_coord_for_mult: The list of coord of the letters add by the player
        :type list_coord_for_mult: list[tuple(int,int)]
        :param board: The board
        :type board: Board
        :return: the score of the word
        :rtype: int
        """

        assert isinstance(list_of_coord, list) and \
            all(isinstance(coord, tuple) for coord in list_of_coord) and \
            all(len(coord) == 2 for coord in list_of_coord) and \
            all(isinstance(coord[0], int) and isinstance(coord[1], int) for coord in list_of_coord), \
            "list_of_coord must be a list of tuple of int"

        assert isinstance(list_coord_for_mult, list) and \
            all(isinstance(coord, tuple) for coord in list_coord_for_mult) and \
            all(len(coord) == 2 for coord in list_coord_for_mult) and \
            all(isinstance(coord[0], int) and isinstance(coord[1], int) for coord in list_coord_for_mult), \
            "list_coord_for_mult must be a list of tuple of int"

        assert isinstance(board, Board), "board must be a Board object"


        # init the score
        score = 0
        # init the word multiplier
        word_multiplier = 1

        # for all tile in the word
        for coord in list_of_coord:
            # get the tile at the coord
            tile = board.get_tile(coord[0], coord[1])
            # add the score of the tile with the multiplier
            score_tile = tile.get_letter().get_value()

            if coord in list_coord_for_mult :
                # if the letter is a new letter
                # use le multiplicator
                score_tile *= tile.get_letter_multiplier()
                # update the word multiplier
                word_multiplier *= tile.get_word_multiplier()

            score += score_tile

        # apply the word multiplier
        return score * word_multiplier

    def _list_of_coord_to_word(self, list_of_coord: list[tuple[int,int]], board: Board):
        """This method convert a list of coords to a word.

        :param list_of_coord: The list of coord of the word
        :type list_of_coord: list[tuple[int,int]]
        :param board: The board
        :type board: Board
        :return: the word
        :rtype: str
        """
        assert isinstance(list_of_coord, list) and \
            all(isinstance(coord, tuple) for coord in list_of_coord) and \
            all(len(coord) == 2 for coord in list_of_coord) and \
            all(isinstance(coord[0], int) and isinstance(coord[1], int) for coord in list_of_coord), \
            "list_of_coord must be a list of tuple of int"

        assert isinstance(board, Board), "board must be a Board object"

        # init the word
        word = ""

        # for all tile in the word
        for coord in list_of_coord:
            # get the tile at the coord
            tile = board.get_tile(coord[0], coord[1])
            # add the letter of the tile to the word
            word += tile.get_letter().get_letter()

        # return the word
        return word
