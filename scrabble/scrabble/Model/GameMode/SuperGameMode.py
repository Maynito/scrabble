from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.Game import Game
from scrabble.Model.Board import Board
from scrabble.Model.GameMode.GameModeType import GameModeType
from scrabble.Model.Player import Player
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Rack import Rack
from scrabble.Model.Tile import Tile
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.History import History
from scrabble.Model.Clock import Clock
from scrabble.Model.Letter import Letter

class SuperGameMode(GameMode):
    """This interface represents a game mode. By default, the game mode is the classic mode."""

    def __init__(self, options: dict[str, any] = {}):
        """Constructor method"""
        assert isinstance(options, dict), "options must be a dictionary"
        super().__init__(options)

    def get_type(self) -> GameModeType:
        """This method returns the type of the game mode.

        :return: The type of the game mode
        :rtype: GameModeType
        """
        return GameModeType.SUPER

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
        letters = self._get_letters_to_draw(lang) * 2 # double the number of letters for 21x21 board

        # Generate the bag of letters
        bag = BagOfLetters(letters)

        history = History()

        # Generate the players
        players = []
        for i in range(start_game.get_nb_players()):
            _id = i
            name = "Player_" + str(i) if len(start_game.get_player_names()) <= i else start_game.get_player_names()[i]
            rack = Rack(bag.draw(7))
            score = 0
            players.append(Player(_id, name, rack, score))

        # Generate the board
        board = Board(21, 21)
        for i in range(21):
            for j in range(21):
                # quadruple the value of the word
                if (i, j) in [(0, 0), (0, 20), (20, 0), (20, 20)]:
                    board.set_tile(i, j, Tile(letter=None, word_multiplier=4))
                # triple the value of the word
                elif (i, j) in [(0, 7), (0, 13), (7, 0), (7, 20), (13, 0), (13, 20), (20, 7), (20, 13),
                                (3, 3), (10, 3), (17, 3), (3, 10), (3, 17), (10, 17), (17, 10), (17, 17)]:
                    board.set_tile(i, j, Tile(letter=None, word_multiplier=3))
                # double the value of the word
                elif (i, j) in [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7,7), (7,13),
                                 (14, 14), (15, 15), (16, 16), (17, 17), (18, 18), (19, 19),
                                (1, 19), (2, 18), (3, 17), (4, 16), (5, 15), (6, 14),(13, 7), (13, 13),
                                 (14, 6), (15, 5), (16, 4), (17, 3), (18, 2), (19, 1),
                                 (1,8), (2,9), (11,2),(12,1), (8,1), (9,2), (2,11), (1,12),
                                 (8,19), (9,18), (11,18), (12,19), (19,8), (18,9), (18,11), (19,12), (10,10)]:
                    board.set_tile(i, j, Tile(letter=None, word_multiplier=2))
                # quadruple the value of the letter
                elif (i, j) in [(2,5),(5,2), (2,15),(5,18), (15,2),(18,5), (15,18),(18,15)]:
                    board.set_tile(i, j, Tile(letter=None, letter_multiplier=4))
                # triple the value of the letter
                elif (i, j) in [(4,1), (1,4), (16,1), (1,16), (4,19), (19,4), (16,19), (19,16),
                                (4,8), (8,4), (16,4), (4,16), (8,19), (19,8), (16,8), (8,16),
                                (8,8), (12,8), (8,12), (12,12), (12,4), (4,12), (12,16), (16,12)]:
                    board.set_tile(i, j, Tile(letter=None, letter_multiplier=3))
                # double the value of the letter
                elif (i, j) in [(0,3), (3,0), (0,17), (17,0), (3,6), (6,3), (10,0), (0,10), (14,3), (3,14), 
                                (20,3), (3,20), (20,17), (17,20), (17,6), (6,17), (20,10), (10,20), (14,17), (17,14),
                                 (10,3), (3,10), (14,10), (10,14), (9,15), (11,15), (15,9), (15,11),
                                 (10,6), (9,5), (11,5), (6,10), (5,9), (5,11)]:
                    board.set_tile(i, j, Tile(letter=None, letter_multiplier=2))
                # Default tiles: no multiplier
                else:
                    board.set_tile(i, j, Tile())

        # Generate the game
        dictionary = Dictionary(lang=lang, path=start_game.get_dictionary_path())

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







