from abc import ABC
import os
from copy import deepcopy

from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Game import Game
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


class GameMode(ABC):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self, options: dict[str, any] = None):
        """Constructor method"""
        # assert self.__class__ != GameMode, "You cannot create an instance of GameMode"
        assert options is None or isinstance(options, dict), "options must be a dictionary"
        self._options = options

    def init_game(self, start_game: StartGame) -> Game:
        """This method initializes the game.

        :param start_game: The start game request
        :type start_game: StartGame
        :return: The game
        :rtype: Game
        """

        assert isinstance(start_game, StartGame), "start_game must be a StartGame object"

        # Get the language of the game
        lang = start_game.get_game_language()

        # Generate all the letters for the bag
        letters = self._get_letters_to_draw(lang)

        # Generate the bag of letters
        bag = BagOfLetters(letters)

        history = History()

        # Generate the players
        players = []
        for i in range(start_game.get_nb_players()):
            _id = i
            name = str(i) if start_game.get_player_names() == [] else start_game.get_player_names()[i]
            rack = Rack(bag.draw(7))
            score = 0
            players.append(Player(_id, name, rack, score))

        # Generate the board

        board = Board(15, 15)
        for i in range(15):
            for j in range(15):
                # red tiles : triple the value of the word
                if (i % 14 == 0 and j % 14 == 0) or (i % 7 == 0 and j % 7 == 0 and i != j):
                    board.set_tile(i, j, Tile(letter=None, word_multiplier=3))
                # pink tiles : double the value of the word
                elif (i == j and ((i < 5) or (i > 9))) or (i == 14 - j and ((i < 5) or (i > 9))):
                    board.set_tile(i, j, Tile(letter=None, word_multiplier=2))
                # light blue tiles : double the value of the letter
                elif (i, j) in [(0, 3), (0, 11), (2, 6), (2, 8), (3, 0), (3, 7), (3, 14), (6, 2), (6, 6), (6, 8),
                                (6, 12), (7, 3), (7, 11),
                                (8, 2), (8, 6), (8, 8), (8, 12), (11, 0), (11, 7), (11, 14), (12, 6), (12, 8), (14, 3),
                                (14, 11)]:
                    board.set_tile(i, j, Tile(letter=None, letter_multiplier=2))
                # blue tiles : triple the value of the letter
                elif (i, j) in [(1, 5), (1, 9), (5, 1), (5, 5), (5, 9), (5, 13), (9, 1), (9, 5), (9, 9), (9, 13),
                                (13, 5), (13, 9)]:
                    board.set_tile(i, j, Tile(letter=None, letter_multiplier=3))
                else:
                    board.set_tile(i, j, Tile())

        # Generate the game
        dictionary = Dictionary(lang=lang)

        game = Game(board, players, bag, dictionary)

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
        BAGS_PATH = os.path.join(RESOURCES_PATH, "bags")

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

    def is_action_valid(self, action: Action, game: Game) -> bool:
        """This method checks if an action is valid.

        :param action: The action to check
        :type action: Action
        :param game: The game
        :type game: Game
        :return: True if the action is valid, False otherwise
        :rtype: bool
        """
        assert isinstance(action, Action), "action must be an Action object"
        assert isinstance(game, Game), "game must be a Game object"

        if game.get_current_player().get_surrendered():
            return False

        if action.get_action_type() == ActionType.WORD_PLACEMENT:
            return self._is_word_placement_valid(action.get_action_data(), game)
        if action.get_action_type() == ActionType.TRADE_LETTERS:
            return self._is_trade_letters_valid(action.get_action_data(), game)
        if action.get_action_type() == ActionType.PASS:
            return True
        if action.get_action_type() == ActionType.SURRENDER:
            return True

        assert False, "Other action ???"

    def apply_action(self, action: Action, game: Game) -> None:
        """This method applies an action to the game.

        :param action: The action to apply
        :type action: Action
        :param game: The game
        :type game: Game
        :return: None ( score for the moment if action is word placement)
        """

        assert isinstance(action, Action), "action must be an Action object"
        assert isinstance(game, Game), "game must be a Game object"

        if action.get_action_type() == ActionType.WORD_PLACEMENT:
            self._apply_word_placement(action.get_action_data(), game)
        if action.get_action_type() == ActionType.TRADE_LETTERS:
            self._apply_trade_letters(action.get_action_data(), game)
        if action.get_action_type() == ActionType.PASS:
            self._apply_pass(game)
        if action.get_action_type() == ActionType.SURRENDER:
            self._apply_surrender(game)

        assert False, "Other action ???"

    def get_next_player(self, game: Game) -> Player:
        """This method returns the next player.

        :param game: The game
        :type game: Game
        :return: The next player
        :rtype: Player
        """
        assert isinstance(game, Game), "game must be a Game object"

        current_player = game.get_current_player()
        players = game.get_players()
        index = players.index(current_player)

        # check if next player surrendered
        while players[index].get_surrendered():
            # todo : order of the list ?
            index = (index + 1) % len(players)

        return players[index]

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
                if player.get_surrendered():
                    nb_surrendered += 1
            if nb_surrendered == len(game.get_players()) - 1:
                return EndType.FORFEIT

        # CHECK END BY FINAL PLAY
        if any(player.get_rack().is_empty() for player in game.get_players()) and len(game.get_bag()) == 0:
            return EndType.FINAL_PLAY

        # CHECK END BY BLOCKING
        if len(game.get_bag()) < 7:
            ret = True
            for player in game.get_players():
                if player.get_nb_skips() < 1:
                    ret = False
                    break
            if ret:
                return EndType.BLOCKING

        # CHECK END BY REFUSAL TO PLAY
        if len(game.get_bag()) >= 7:
            ret = True
            for player in game.get_players():
                if player.get_nb_skips() < 3:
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
                if _rank > 0 and player.get_score() == sorted_players[_rank-1].get_score():
                    player.set_rank(sorted_players[_rank-1].get_rank())
                else:
                    player.set_rank(rank)
                    rank += 1


        return None

    def _apply_word_placement(self, action: WordPlacement, game: Game) -> None:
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
        # Get the word
        word = action.get_word()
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
                if word[i] in player.get_rack():
                    game.get_board().fill_tile(x_i, y_i, word[i])
                    player.get_rack().remove(word[i])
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
        if number_to_draw > 0:
            for letter in game.get_bag().draw(number_to_draw):
                player.get_rack().add(letter)

        # Update the history
        # todo : not implemented yet

        return None

    def _apply_trade_letters(self, action: TradeLetters, game: Game) -> None:
        """This method applies a trade letters to the game.

        :param action: The trade letters
        :type action: TradeLetters
        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(action, TradeLetters), "action must be a TradeLetters object"
        assert isinstance(game, Game), "game must be a Game object"

        # todo : implement the trade letters

        # todo : update the history (not implemented yet)

        return None

    def _apply_pass(self, game: Game) -> None:
        """This method applies a pass to the game.

        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(game, Game), "game must be a Game object"

        # todo : implement the pass

        # todo : update the history (not implemented yet)

        return None

    def _apply_surrender(self, game: Game) -> None:
        """This method applies a surrender to the game.

        :param game: The game
        :type game: Game
        :return: None
        """

        assert isinstance(game, Game), "game must be a Game object"

        # todo : implement the surrender

        # todo : update the history (not implemented yet)

        return None

    def _is_trade_letters_valid(self, action: TradeLetters, game: Game) -> bool:
        """This method checks a trade letters is valid.

        :param action: The trade letters
        :type action: TradeLetters
        :param game: The game
        :type game: Game
        :return: True if the trade letters is valid, False otherwise
        :rtype: bool
        """
        assert isinstance(action, TradeLetters), "action must be a TradeLetters object"
        assert isinstance(game, Game), "game must be a Game object"

        # Check if the player has the letters in his rack
        for letter in action.get_letters():
            if letter not in game.get_current_player().get_rack().get_letters():
                return False

        # Check if the bag has enough letters (7)
        if len(game.get_bag()) < 7:
            return False

        return True

    def _is_word_placement_valid(self, action: WordPlacement, game: Game):
        """This method checks a word placement is valid.

        :param action: The placement to check
        :type action: WordPlacement
        :param game: The game
        :type game: Game
        :return: True if the placement is valid, False otherwise
        :rtype: bool
        """
        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"

        # todo : need update after the rework of WordPlacement

        # Check position of the word in the board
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
        if not dictionary.is_word_in(action.get_word_str().lower()) :
            return False

        # the list of the coord of the tiles add by the word
        coord = []
        # Create the new board with the word
        new_board = deepcopy(game.get_board())

        for i in range(len(action.get_word())):
            # Check if the word is in horizontal or vertical
            if action.get_direction() == Direction.HORIZONTAL:
                # Fill the tile with the letter of the word
                new_board.fill_tile(action.get_x() + i, action.get_y(), action.get_word()[i])
                # Add the coord of the tile only if the tile is empty
                if game.get_board().get_tile(action.get_x() + i, action.get_y()).is_empty():
                    coord.append((action.get_x() + i, action.get_y()))
            else:
                # Fill the tile with the letter of the word
                new_board.fill_tile(action.get_x(), action.get_y() + i, action.get_word()[i])
                # Add the coord of the tile only if the tile is empty
                if game.get_board().get_tile(action.get_x(), action.get_y() + i).is_empty():
                    coord.append((action.get_x(), action.get_y() + i))

        # Create the list of all word generated by the new one
        other_words = self._get_all_word_created(
            coord,
            action.get_direction(),
            new_board
        )

        # Check all the generated words if they are valid
        for word in other_words:
            word = self._list_of_tile_to_word(word)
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

        # todo : need update after the rework of WordPlacement

        assert isinstance(action, WordPlacement), "action must be a WordPlacement object"
        assert isinstance(game, Game), "game must be a Game object"
        assert isinstance(coord_filled, list) and \
               all(isinstance(coord, tuple) for coord in coord_filled) and \
               all(len(coord) == 2 for coord in coord_filled) and \
               all(isinstance(coord[0], int) and isinstance(coord[1], int) for coord in coord_filled), \
            "coord_filled must be a list of tuple of int"

        # list of tiles of the word
        word = []
        # list of coord of the tiles add by the word
        coord = []
        # Create the new board with the word
        new_board = deepcopy(game.get_board())

        for i in range(len(action.get_word())):
            # Check if the word is in horizontal or vertical
            if action.get_direction() == Direction.HORIZONTAL:
                # Fill the tile with the letter of the word
                new_board.fill_tile(action.get_x() + i, action.get_y(), Letter(action.get_word()[i], 1))
                # Add the tile to the list of the word
                word.append(new_board.get_tile(action.get_x() + i, action.get_y()))
                # Add the coord of the tile only if the tile is empty
                if game.get_board().get_tile(action.get_x() + i, action.get_y()).is_empty():
                    coord.append((action.get_x() + i, action.get_y()))
            else:
                # Fill the tile with the letter of the word
                new_board.fill_tile(action.get_x(), action.get_y() + i, Letter(action.get_word()[i], 1))
                # Add the tile to the list of the word
                word.append(new_board.get_tile(action.get_x(), action.get_y() + i))
                # Add the coord of the tile only if the tile is empty
                if game.get_board().get_tile(action.get_x(), action.get_y() + i).is_empty():
                    coord.append((action.get_x(), action.get_y() + i))

        # Init the score
        score = self._get_one_word_score(word)

        # Create the list of all word generated by the new one
        other_words = self._get_all_word_created(
            coord,
            action.get_direction(),
            new_board
        )

        # Check all the generated words if they are valid
        for word in other_words:
            score += self._get_one_word_score(word)

        return score

    def _get_all_word_created(self, coords: list[tuple], direction: Direction, board: Board):
        """This method compile all the words created by the new word.

        :param coords: a list of tuple of the coord of the tiles add by the word
        :type coords: list[tuple]
        :param direction: The direction of the word
        :type direction: Direction
        :param board: The board
        :type board: Board
        :return: the list of words in form of list of tile
        :rtype: List[[Tile]]
        """

        assert isinstance(coords, list) and all(
            isinstance(coord, tuple) for coord in coords), "coords must be a list of tuple"
        assert isinstance(direction, Direction), "direction must be a Direction object"
        assert isinstance(board, Board), "board must be a Board object"

        # Init the list of words
        words = []
        # For all letter of the words
        for tile in coords:

            # Get the word created, if there is one
            word = self._get_adjacent_word(tile[0], tile[1], direction, board)
            if word != []:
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
        :return: the he list of tile of the word
        :rtype: List[Tile]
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
                word.append(current_tile)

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

    def _get_one_word_score(self, list_of_tile: list[Tile]):
        """This method calculate the score of one word.

        :param list_of_tile: The list of tile of the word
        :type list_of_tile: list[Tile]
        :return: the score of the word
        :rtype: int
        """

        assert isinstance(list_of_tile, list) and all(
            isinstance(tile, Tile) for tile in list_of_tile), "list_of_tile must be a list of Tile"

        # init the score
        score = 0
        # init the word multiplier
        word_multiplier = 1

        # for all tile in the word
        for tile in list_of_tile:
            # add the score of the tile with the multiplier
            score += tile.get_letter().get_value() * tile.get_letter_multiplier()
            # update the word multiplier
            word_multiplier *= tile.get_word_multiplier()

        # apply the word multiplier
        return score * word_multiplier

    def _list_of_tile_to_word(self, list_of_tile: list[Tile]):
        """This method convert a list of tile to a word.

        :param list_of_tile: The list of tile of the word
        :type list_of_tile: list[Tile]
        :return: the word
        :rtype: str
        """
        assert isinstance(list_of_tile, list) and all(
            isinstance(tile, Tile) for tile in list_of_tile), "list_of_tile must be a list of Tile"

        # init the word
        word = ""

        # for all tile in the word
        for tile in list_of_tile:
            # add the letter of the tile to the word
            word += tile.get_letter().get_letter()

        # return the word
        return word
