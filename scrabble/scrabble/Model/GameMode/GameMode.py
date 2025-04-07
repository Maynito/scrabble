import os
from abc import ABC, abstractmethod

import scrabble.services.scrabble_pattern_infinite_extended as spie
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Model.AI.AiType import AiType
from scrabble.Model.AI.Ai_random import RandomAI
from scrabble.Model.AI.Ai_tactical import TacticalAI
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Board import Board
from scrabble.Model.Clock import Clock
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.Game import Game
from scrabble.Model.Game import GameObject
from scrabble.Model.GameMode.EndType import EndType
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.History import History
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile


class GameMode(ABC):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self, options: dict[str, any] = None):
        """Constructor method"""
        # assert self.__class__ != GameMode, "You cannot create an instance of GameMode"
        assert options is None or isinstance(
            options, dict), "options must be a dictionary"
        self._options = options

    @abstractmethod
    def get_type(self) -> GameModeType:
        """This method returns the type of the game mode.

        :return: The type of the game mode
        :rtype: GameModeType
        """
        assert False, "Abstract method, you need to implement it in the child class"

    def _get_board_classic_extended(self, size: int) -> Board:
        """
        This method returns the classic scrabble board with the given size.

        :param size: The size of the board, must be odd and greater than 0
        :type size: int
        :return: The classic scrabble board
        :rtype: Board
        """

        assert isinstance(size, int), "size must be an integer"
        assert size > 0, "size must be greater than 0"
        assert size % 2 == 1, "size must be odd"

        board_str = spie.get_scrabble_board(size)

        def _get_tile_from_board_str(i, j) -> Tile:
            if board_str[i][j] == '--':
                return Tile()
            else:
                str = board_str[i][j]

                coef = str[:-1]  # remove the last character (L or W)
                # convert the string to int
                coef = int(coef)

                if str[-1] == 'L':
                    return Tile(letter_multiplier=coef)
                elif str[-1] == 'W':
                    return Tile(word_multiplier=coef)
                else:
                    assert False, "scrabble pattern infinite extended error"

        board = Board(size, size)
        for i in range(size):
            for j in range(size):
                board.set_tile(i, j, _get_tile_from_board_str(i, j))

        return board

    def _get_bag_letters_from_lang(self, lang: str) -> list[Letter]:
        """This method returns the letters to draw.

        :param lang: The language
        :type lang: str
        :return: The letters to draw
        :rtype: list[Letter]
        """

        # add here if new language in bags/classic/lang.txt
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

    def _ask_default_init(self, start_game: StartGame, game_object: GameObject) -> Board | list[
            Player] | BagOfLetters | Dictionary | History | Clock | ControllerException:
        """This method asks a specific classic initialization of the game object.

        :param start_game: The start game request
        :type start_game: StartGame
        :param game_object: The game object
        :type game_object: GameObject
        :return: The game object initialized or a ControllerException if the initialization failed
        :rtype: Board | list[Player] | BagOfLetters | Dictionary | History | Clock | ControllerException

        SPECIFICATION:

            GameObject.PLAYERS -> players racks empty

            GameObject.CLOCK -> return a clock with the "given" players from the start_game

        """
        assert isinstance(
            start_game, StartGame), "start_game must be a StartGame object"
        assert isinstance(
            game_object, GameObject), "game_object must be a GameObject object"

        if game_object == GameObject.BOARD:
            board = self._get_board_classic_extended(15)
            return board

        if game_object == GameObject.PLAYERS or game_object == GameObject.CLOCK:

            if start_game.get_nb_players() < 1 or start_game.get_nb_players() > 4:
                return ControllerException(ExceptionCode.INVALID_NUMBER_OF_PLAYERS, None)
            players = []

            def _is_ai(index: int) -> bool:
                return (index + 1) in start_game.get_player_ai()

            ai_count = 0
            for i in range(start_game.get_nb_players()):
                _id = i
                name = ""
                ai = None

                if _is_ai(i):
                    ai_modes = start_game.get_ai_modes()
                    ai_mode = ai_modes[ai_count][0]

                    # add AI here if new AI in the project
                    try:
                        if ai_mode == AiType.RANDOM:
                            ai = RandomAI(ai_modes[ai_count][1], self)
                        elif ai_mode == AiType.TACTICAL:
                            ai = TacticalAI(ai_modes[ai_count][1], self)
                    except:
                        return ControllerException(ExceptionCode.AI_INVALID_PARAM, None)

                    name = ai.get_name()
                    ai_count += 1
                else:
                    name = "Player_" + str(i) if len(start_game.get_player_names()) <= (i - ai_count) else \
                        start_game.get_player_names()[i - ai_count]

                players.append(Player(_id, name, Rack([]), ai=ai))

            if game_object == GameObject.PLAYERS:
                return players

            # Generate the clock

            # blitz mode
            clock = None
            if start_game.is_blitz():

                times = start_game.get_blitz_time()

                # fill default time 1800
                need_to_fill = len(players) - len(times)
                if need_to_fill > 0:
                    times += [1800] * need_to_fill
                if need_to_fill < 0:
                    times = times[:len(players)]

                clock = Clock(times, players)

            return clock

        if game_object == GameObject.HISTORY:
            history = History()
            return history

        # bag or dictionary

        # Get the language of the game
        lang = start_game.get_game_language()

        if game_object == GameObject.BAG:
            # Generate all the letters for the bag
            try:
                letters = self._get_bag_letters_from_lang(lang)
            except:
                return ControllerException(ExceptionCode.INVALID_LANGUAGE, None)

            # Generate the bag of letters
            bag = BagOfLetters(letters)

            return bag

        if game_object == GameObject.DICTIONARY:
            try:
                dictionary = Dictionary(
                    lang=lang, path=start_game.get_dictionary_path())
            except:
                return ControllerException(ExceptionCode.DICTIONARY_NOT_FOUND, None)

            return dictionary

    def init_game(self, start_game: StartGame) -> Game | ControllerException:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game or a ControllerException if the game cannot be initialized
        :rtype: Game | ControllerException
        """

        assert isinstance(
            start_game, StartGame), "start_game must be a StartGame object"

        # Generate the board
        board = self._ask_default_init(start_game, GameObject.BOARD)
        if isinstance(board, ControllerException):
            return board

        # Generate the players
        players = self._ask_default_init(start_game, GameObject.PLAYERS)
        if isinstance(players, ControllerException):
            return players

        # Generate the bag of letters
        bag = self._ask_default_init(start_game, GameObject.BAG)
        if isinstance(bag, ControllerException):
            return bag

        # Generate the dictionary
        dictionary = self._ask_default_init(start_game, GameObject.DICTIONARY)
        if isinstance(dictionary, ControllerException):
            return dictionary

        # Generate the history
        history = self._ask_default_init(start_game, GameObject.HISTORY)
        if isinstance(history, ControllerException):
            return history

        # Generate the clock
        clock = self._ask_default_init(start_game, GameObject.CLOCK)
        if isinstance(clock, ControllerException):
            return clock

        # fill the players racks
        for player in players:
            player.get_rack().add_multiple(bag.draw(7))

        game = Game(board=board, players=players, bag=bag,
                    dictionary=dictionary, history=history, clock=clock)

        return game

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

        assert game.get_current_player().is_surrendered(
        ) == False, "Current player is surrendered ???"

        if action.get_action_type() == ActionType.WORD_PLACEMENT:
            result = self._is_word_placement_valid_with_score(
                action.get_action_data(), game)
            if isinstance(result, ControllerException):
                return result
            return True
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
            self._apply_word_placement(
                action.get_action_data(), game, elapsed_time=elapsed_time)
            return
        if action.get_action_type() == ActionType.TRADE_LETTERS:
            self._apply_trade_letters(
                action.get_action_data(), game, elapsed_time=elapsed_time)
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

            result = self._is_word_placement_valid_with_score(
                word_placement, game)

            if isinstance(result, ControllerException):
                return False, 0

            return True, result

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
        assert isinstance(
            end_type, EndType), "end_type must be an EndType object"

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
                            last_player.set_score(
                                last_player.get_score() + letter.get_value())

            sorted_players = sorted(
                players, key=lambda x: x.get_score(), reverse=True)
            rank = 1

            for _rank, player in enumerate(sorted_players):
                if not player.is_surrendered():
                    if _rank > 0 and player.get_score() == sorted_players[_rank - 1].get_score():
                        player.set_rank(sorted_players[_rank - 1].get_rank())
                    else:
                        player.set_rank(rank)
                        rank += 1

        return None

    def _apply_word_placement(self, word_placement: WordPlacement, game: Game, elapsed_time: int = 0) -> None:
        """This method applies a word placement to the game and add the score to the player.

        :param word_placement: The word placement, must to be valid
        :type word_placement: WordPlacement
        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(
            word_placement, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"

        result = self._is_word_placement_valid_with_score(word_placement, game)
        if isinstance(result, ControllerException):
            assert False, "the word placement is not valid, but it should be ???"

        score = result

        # Get the player
        player = game.get_current_player()
        player.set_nb_skips(0)
        # Get the word with letter blank set at true letter
        word = word_placement.get_word()

        # Get the coord of the word
        x = word_placement.get_x()
        y = word_placement.get_y()
        # Get the direction of the word
        direction = word_placement.get_direction()

        # create a copy of the word with blank letter "unset" for remove the letter from the rack
        # because the blank letter are not set in the rack
        word_clear = word.copy()
        for i in range(len(word_clear)):
            if word_clear[i].is_blank():
                word_clear[i] = Letter(
                    value=word_clear[i].get_value(), blank=True)

        # Apply the word to the board
        inc = {Direction.HORIZONTAL: (1, 0), Direction.VERTICAL: (0, 1)}

        for i in range(len(word)):
            x_i = x + i * inc[direction][0]
            y_i = y + i * inc[direction][1]
            if game.get_board().get_tile(x_i, y_i).is_empty():
                if word_clear[i] in player.get_rack():
                    game.get_board().fill_tile(x_i, y_i, word[i])
                    player.get_rack().remove(word_clear[i])
                else:
                    assert False, "Letter not in rack, is_action_valid wrong ?"
            else:
                if game.get_board().get_tile(x_i, y_i).get_letter() != word[i]:
                    assert False, "Letter not the same as the one on the board, is_action_valid wrong ?"

        # update the score of the player
        player.add_score(score)

        # Update the rack of the player
        number_to_draw = min(len(game.get_bag()), len(
            word_placement.get_player_letters_index()))
        drawn_letters = []
        if number_to_draw > 0:
            drawn_letters = game.get_bag().draw(number_to_draw)
            for letter in drawn_letters:
                player.get_rack().add(letter)

        # Update the history
        game.get_history().add_word_placement(game.get_current_player(), word_placement, drawn_letters, elapsed_time,
                                              score)

        return None

    def _apply_trade_letters(self, action: TradeLetters, game: Game, elapsed_time: int = 0) -> None:
        """This method applies a trade letters to the game.

        :param action: The trade letters
        :type action: TradeLetters
        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(
            action, TradeLetters), "action must be a TradeLetters object"
        assert isinstance(game, Game), "game must be a Game object"

        player = game.get_current_player()

        letters_to_trade = action.get_letters()
        player.set_nb_skips(0)

        letters_draw = game.get_bag().draw(len(letters_to_trade))

        for letter in letters_to_trade:
            player.get_rack().remove(letter)
            game.get_bag().add(letter)

        for letter in letters_draw:
            player.get_rack().add(letter)

        # Update the history
        game.get_history().add_trade_letters(
            game.get_current_player(), action, letters_draw, elapsed_time)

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
        assert isinstance(
            action, TradeLetters), "action must be a TradeLetters object"
        assert isinstance(game, Game), "game must be a Game object"

        # Check if the bag has enough letters (7)
        if len(game.get_bag()) < 7:
            return ControllerException(ExceptionCode.BAG_TOO_SMALL, None)

        rack_letters = game.get_current_player().get_rack().get_letters().copy()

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

    def _is_word_placement_valid_with_score(self, word_placement: WordPlacement,
                                            game: Game) -> int | ControllerException:
        """This method checks a word placement is valid and return the score. Otherwise, it returns a ControllerException.

        :param word_placement: The placement to check
        :type word_placement: WordPlacement
        :param game: The game
        :type game: Game
        :return: Return the score if the word placement is valid, otherwise a ControllerException
        :rtype: int | ControllerException
        """
        assert isinstance(
            word_placement, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"
        assert game.get_board().is_init(), "The board need to be initialized"

        word_letters = word_placement.get_word()
        player_letters_index = word_placement.get_player_letters_index()
        direction = word_placement.get_direction()
        x = word_placement.get_x()
        y = word_placement.get_y()

        # check x, y
        if x < 0 or x >= game.get_board().get_width() or y < 0 or y >= game.get_board().get_height():
            return ControllerException(ExceptionCode.INVALID_POSITION)

        player_letters_with_coord = []  # (letter, (x, y))
        for index in player_letters_index:
            if direction == Direction.HORIZONTAL:
                player_letters_with_coord.append(
                    (word_letters[index], (x + index, y)))
            else:
                player_letters_with_coord.append(
                    (word_letters[index], (x, y + index)))

        # if the board is blank, the word must be placed in the center, the center must be filled
        if game.get_board().is_blank():
            end_x = x + (len(word_letters) - 1) * \
                (1 if direction == Direction.HORIZONTAL else 0)
            end_y = y + (len(word_letters) - 1) * \
                (1 if direction == Direction.VERTICAL else 0)

            center_x = game.get_board().get_width() // 2
            center_y = game.get_board().get_height() // 2

            # Check if the word passes through the center (7, 7)
            if direction == Direction.HORIZONTAL:
                if not (x <= center_x <= end_x and y == center_y):
                    return ControllerException(ExceptionCode.INVALID_POSITION)
            elif direction == Direction.VERTICAL:
                if not (y <= center_y <= end_y and x == center_x):
                    return ControllerException(ExceptionCode.INVALID_POSITION)

        # check if top or left n is correctly empty or border
        # check if the end of the word is empty or border
        # check if the word, doesn't leave the board
        # and if the word touch a letter already on the board
        else:

            if direction == Direction.HORIZONTAL:
                if x - 1 >= 0:
                    if not game.get_board().get_tile(x - 1, y).is_empty():
                        return ControllerException(ExceptionCode.INVALID_POSITION)
                if x + len(word_letters) < game.get_board().get_width():
                    if not game.get_board().get_tile(x + len(word_letters), y).is_empty():
                        return ControllerException(ExceptionCode.INVALID_POSITION)

            if direction == Direction.VERTICAL:
                if y - 1 >= 0:
                    if not game.get_board().get_tile(x, y - 1).is_empty():
                        return ControllerException(ExceptionCode.INVALID_POSITION)
                if y + len(word_letters) < game.get_board().get_height():
                    if not game.get_board().get_tile(x, y + len(word_letters)).is_empty():
                        return ControllerException(ExceptionCode.INVALID_POSITION)

            touch = False

            for _, coord in player_letters_with_coord:

                _x = coord[0]
                _y = coord[1]

                if _x < 0 or _x >= game.get_board().get_width() or _y < 0 or _y >= game.get_board().get_height():
                    return ControllerException(ExceptionCode.INVALID_POSITION)

                # top
                if _y - 1 >= 0:
                    if not game.get_board().get_tile(_x, _y - 1).is_empty():
                        touch = True
                        break

                # bottom
                if _y + 1 < game.get_board().get_height():
                    if not game.get_board().get_tile(_x, _y + 1).is_empty():
                        touch = True
                        break

                # left
                if _x - 1 >= 0:
                    if not game.get_board().get_tile(_x - 1, _y).is_empty():
                        touch = True
                        break

                # right
                if _x + 1 < game.get_board().get_width():
                    if not game.get_board().get_tile(_x + 1, _y).is_empty():
                        touch = True
                        break

            if not touch:
                return ControllerException(ExceptionCode.INVALID_POSITION)

        total_score = 0

        if len(player_letters_index) == 7:
            total_score += 50

        # Check the main word
        result = self._is_word_placement_valid_with_score_mono_check(
            word_placement, game)

        if isinstance(result, ControllerException):
            return result

        total_score += result

        # Check all the crossing words

        word_placement_list = []
        for letter, coord in player_letters_with_coord:
            dir = direction
            if direction == Direction.HORIZONTAL:
                dir = Direction.VERTICAL
            else:
                dir = Direction.HORIZONTAL

            result = self._get_word_placement_involved(
                game, coord[0], coord[1], letter, dir)
            if result:
                word_placement_list.append(result)

        for _word_placement in word_placement_list:
            # Check if the word placement is valid
            result = self._is_word_placement_valid_with_score_mono_check(
                _word_placement, game)

            if isinstance(result, ControllerException):
                return result

            total_score += result

        return total_score

    def _is_word_placement_valid_with_score_mono_check(self, word_placement: WordPlacement,
                                                       game: Game) -> int | ControllerException:
        """This method checks a word placement is valid and return the score. Otherwise, it returns a ControllerException.
        The specificity of this method is that it only checks only the main word, not the words crossing it.

        :param word_placement: The placement to check
        :type word_placement: WordPlacement
        :param game: The game
        :type game: Game
        :return: Return the score if the word placement is valid, otherwise a ControllerException
        :rtype: int | ControllerException
        """
        assert isinstance(
            word_placement, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"
        assert game.get_board().is_init(), "The board need to be initialized"

        word_letters = word_placement.get_word()
        letter_index = word_placement.get_player_letters_index()
        direction = word_placement.get_direction()
        x = word_placement.get_x()
        y = word_placement.get_y()

        if not game.get_board().is_valid_coordinate(x, y):
            return ControllerException(ExceptionCode.INVALID_POSITION)

        player_letters_with_coord = []  # (letter, (x, y))
        for index in letter_index:
            if direction == Direction.HORIZONTAL:

                if x + index >= game.get_board().get_width():
                    return ControllerException(ExceptionCode.INVALID_POSITION)

                player_letters_with_coord.append(
                    (word_letters[index], (x + index, y)))
            else:

                if y + index >= game.get_board().get_height():
                    return ControllerException(ExceptionCode.INVALID_POSITION)

                player_letters_with_coord.append(
                    (word_letters[index], (x, y + index)))

        board_letters_with_coord = []  # (letter, (x, y))
        for index in range(len(word_letters)):
            if not index in letter_index:
                if direction == Direction.HORIZONTAL:

                    if x + index >= game.get_board().get_width():
                        return ControllerException(ExceptionCode.INVALID_POSITION)

                    board_letters_with_coord.append(
                        (word_letters[index], (x + index, y)))
                else:

                    if y + index >= game.get_board().get_height():
                        return ControllerException(ExceptionCode.INVALID_POSITION)

                    board_letters_with_coord.append(
                        (word_letters[index], (x, y + index)))

        ### Check if the main word is valid ###

        # Check if the main word exists
        word = word_placement.get_word_str()
        if not game.get_dictionary().is_word_in(word):
            return ControllerException(ExceptionCode.INVALID_WORDS, [word])

        # Check if the player has the letters in his rack
        rack_letters = game.get_current_player().get_rack().get_letters().copy()
        missing_letters = []
        for letter, _ in player_letters_with_coord:

            if letter.is_blank():
                if letter.get_letter() == "?":
                    return ControllerException(ExceptionCode.BLANK_LETTER_NOT_SET)
                # else "unset" the letter, because not set in the rack
                letter = Letter("?", letter.get_value(), blank=True)

            if letter in rack_letters:
                rack_letters.remove(letter)
            else:
                missing_letters.append(letter)

        if len(missing_letters) > 0:
            return ControllerException(ExceptionCode.LETTER_NOT_IN_RACK, missing_letters)

        # Check if on the board the letters want to be placed are well empty
        for letter, coord in player_letters_with_coord:
            if not game.get_board().get_tile(coord[0], coord[1]).is_empty():
                return ControllerException(ExceptionCode.INVALID_POSITION)

        # Check if the board letters is placed on the board
        for letter, coord in board_letters_with_coord:
            if game.get_board().get_tile(coord[0], coord[1]).get_letter() != letter:
                return ControllerException(ExceptionCode.INVALID_POSITION)

        # Calculate the score
        score = 0
        word_multiplier = 1

        for letter, coord in player_letters_with_coord:
            # get the tile
            tile = game.get_board().get_tile(coord[0], coord[1])

            # add the letter score
            score += letter.get_value() * tile.get_letter_multiplier()

            # add the word multiplier
            word_multiplier *= tile.get_word_multiplier()

        for letter, coord in board_letters_with_coord:
            # get the tile
            tile = game.get_board().get_tile(coord[0], coord[1])

            # add the letter score
            score += letter.get_value()  # not multiplier, because already used by a previous move

            # not add the word multiplier, because already used by a previous move

        return score * word_multiplier

    def _get_word_placement_involved(self, game: Game, x: int, y: int, letter_player: Letter,
                                     direction: Direction) -> WordPlacement | None:
        """
        This method returns the crossing word placement involved by the coordinates and the direction,
        or None if there is no crossing word.

        :param game: The game
        :type game: Game
        :param x: The x coordinate of the letter player want to place
        :type x: int
        :param y: The y coordinate of the letter player want to place
        :type y: int
        :param letter_player: The letter player
        :type letter_player: Letter
        :param direction: The direction
        :type direction: Direction
        :return: The word placement involved, or None if there is no crossing word
        :rtype: WordPlacement
        """

        assert isinstance(game, Game), "game must be a Game object"
        assert isinstance(x, int), "x must be an int"
        assert isinstance(y, int), "y must be an int"
        assert isinstance(
            letter_player, Letter), "letter_player must be a Letter object"
        assert isinstance(
            direction, Direction), "direction must be a Direction object"

        dx = 0
        dy = 0

        if direction == Direction.HORIZONTAL:
            dx = 1
        else:
            dy = 1

        board = game.get_board()

        board_width = board.get_width()
        board_height = board.get_height()

        # find the start x and y
        # from the coordinate, go to the left or up until find a empty tile or the border

        start_x = x
        start_y = y

        _x = x + dx * -1
        _y = y + dy * -1

        while 0 <= _x < board_width and 0 <= _y < board_height:
            tile = board.get_tile(_x, _y)
            if tile.is_empty():
                break
            else:
                start_x = _x
                start_y = _y
                _x += dx * -1
                _y += dy * -1

        # find the end x and y
        # from the coordinate, go to the right or down until find a empty tile or the border

        end_x = x
        end_y = y

        _x = x + dx
        _y = y + dy

        while 0 <= _x < board_width and 0 <= _y < board_height:
            tile = board.get_tile(_x, _y)
            if tile.is_empty():
                break
            else:
                end_x = _x
                end_y = _y
                _x += dx
                _y += dy

        # calculate the index of the letter in the word
        letter_index = 0
        if direction == Direction.HORIZONTAL:
            letter_index = x - start_x
        else:
            letter_index = y - start_y

        # create the word
        word = []
        for _x in range(start_x, end_x + 1):
            for _y in range(start_y, end_y + 1):  # not really 2d traversal
                if _x == x and _y == y:
                    word.append(letter_player)
                else:
                    word.append(game.get_board().get_tile(_x, _y).get_letter())

        if len(word) > 1:
            return WordPlacement(word, [letter_index], start_x, start_y, direction)
        else:
            return None
