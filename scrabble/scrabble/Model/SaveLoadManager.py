import os
import time

from scrabble.Model.Model import Model

from scrabble.Model.Game import Game
from scrabble.Model.Tile import Tile
from scrabble.Model.Board import Board
from scrabble.Model.Player import Player
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Letter import Letter
from scrabble.Model.Rack import Rack
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.Clock import Clock
from scrabble.Model.Timer import Timer
from scrabble.Model.History import History

from scrabble.Model.GameMode.GameMode import GameMode
from scrabble.Model.GameMode.ClassicGameMode import ClassicGameMode
from scrabble.Model.GameMode.SuperGameMode import SuperGameMode
from scrabble.Model.AI.Ai import Ai
from scrabble.Model.AI.Ai_random import RandomAI
from scrabble.Model.AI.Ai_tactical import TacticalAI
from scrabble.Model.AI.AiType import AiType


class SaveLoadManager:
    """This class represents the 
    """

    def save(self, model: Model, path: str = None) -> bool:
        """This method saves the model to a file.

        :param model: The model to save
        :type model: Model
        :param path: The filename to save the model to
        :type path: str
        :return: None
        """

        assert isinstance(model, Model)
        assert isinstance(path, str | None)

        SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
        SCRABBLE_PATH = os.path.dirname(SCRIPT_PATH)
        RESOURCES_PATH = os.path.join(SCRABBLE_PATH, "resources")
        SAVE_PATH = os.path.join(RESOURCES_PATH, "saves")

        def _get_default_filename():
            date_time = time.strftime("%Y%m%d-%H%M%S")
            return f"ScrabbleSave_{date_time}.txt"

        if path is None:
            path = os.path.join(SAVE_PATH, _get_default_filename())
        else:
            filename, ext = os.path.splitext(path)
            if os.path.isdir(path):
                path = os.path.join(path, _get_default_filename())
            elif not ext == ".txt":
                path += ".txt"

        if os.path.exists(path):
            path = self._get_unique_filename(path)

        try:
            file = open(path, "w")
        except:
            return False

        file.write("# ScrabbleGameMode \n")

        game_mode = model.get_game_mode()

        file.write(str(game_mode) + " \n")

        file.write("# Game \n")

        game = model.get_game()

        if game is not None:
            self._save_game(file, game)

        file.close()

        return True

    def load(self, path: str) -> Model | None:
        """This method loads a model from a file.

        :param path: The filename to load the model from
        :type path: str
        :return: The loaded model
        :rtype: Model | None
        """

        assert isinstance(path, str | None)

        try:
            file = open(path, 'r')
        except:
            return None

        model = None
        for line in file:
            objects = line.split(" ")
            if objects[0] == "#":
                match objects[1]:
                    case "ScrabbleGameMode":
                        line = file.readline().split(" ")[0]
                        if line == "ClassicGameMode":
                            self._game_mode = ClassicGameMode()
                        elif line == "SuperGameMode":
                            self._game_mode = SuperGameMode()
                        model = Model(self._game_mode)
                    case "Game":
                        game = self._load_game(file)
                        model.set_game(game)
        file.close()

        return model

####################################################################
######################## Annexe Functions ##########################
####################################################################

    def _get_unique_filename(self, path: str):
        """This method build a unique name for a file

        :param path: The path of the file we want to make unique
        :type path: str
        :return: A unique name for a file
        :rtype: str
        """

        assert isinstance(path, str)

        filename, ext = os.path.splitext(path)

        counter = 1
        new_path = filename

        while os.path.exists(new_path + ext):
            new_path = f"{filename}({counter})"
            counter += 1

        return new_path + ext

####################################################################
########################## Load Functions ##########################
####################################################################

    def _load_game(self, file) -> Game:
        """This method loads a game from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded game
        :rtype: Game
        """

        # assert isinstance(file, file)

        players = []
        current_player = None
        board = None
        bag = None
        dictionary = None
        history = None
        history_stack = {}
        redo_stack = {}
        clock = None

        for line in file:
            objects = line.split(" ")
            if objects[0] == "#":
                match objects[1]:
                    case "Players":
                        nb_players = int(file.readline())
                        for i in range(nb_players):
                            players.append(self._load_player(file))
                    case "CurrentPlayer":
                        current_player = self._load_player(file)
                    case "Board":
                        board = self._load_board(file)
                    case "BagOfLetters":
                        bag = self._load_bag_of_letters(file)
                    case "Dictionary":
                        dictionary = self._load_dictionary(file)
                    case "Clock":
                        clock = self._load_clock(file, players)
                    case "HistoryStack":
                        history_stack = self._load_history(file)
                    case "RedoStack":
                        redo_stack = self._load_history(file, True)

        history_dict = {"history_stack": history_stack,
                        "redo_stack": redo_stack}

        history = History(history_dict)

        game = Game(board, players, bag, dictionary, history, clock)

        for player in players:
            if player == current_player:
                game.set_current_player(player)
                return game

        assert False, "Current player not found in players list"

    def _load_player(self, file) -> Player:
        """This method loads a player from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded player
        :rtype: Player
        """

        # assert isinstance(file, file)

        objects = file.readline().split(" ")

        playerID = int(objects[0])
        name = objects[1].replace("_", " ")
        score = int(objects[2])
        nb_skips = int(objects[3])
        surrendered = True if objects[4] == "True" else False
        rank = int(objects[5])
        ai = None
        if len(objects) > 6:
            if objects[6] == "RANDOM":
                ai = RandomAI({}, self._game_mode)
            elif objects[6] == "TACTICAL":
                difficulty = int(objects[7])
                ai = TacticalAI({"difficulty": difficulty}, self._game_mode)

        rack = self._load_rack(file)
        player = Player(playerID, name, rack, score, nb_skips, ai)
        player.set_surrendered(surrendered)
        if rank != -1:
            player.set_rank(rank)

        return player

    def _load_rack(self, file) -> Rack:
        """This method loads a rack from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded rack
        :rtype: Rack
        """

        # assert isinstance(file, file)

        objects = file.readline().split(" ")

        letters = []

        for letter in objects:
            if letter == "\n":
                continue
            letter = letter.split(",")
            if letter[2] == "True":
                is_blank = True
            else:
                is_blank = False
            letters.append(Letter(letter[0], int(letter[1]), is_blank))

        return Rack(letters)

    def _load_board(self, file) -> Board:
        """This method loads a board from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded board
        :rtype: Board
        """

        # assert isinstance(file, file)
        objects = file.readline().split(" ")

        height = int(objects[0])
        width = int(objects[1])

        board = Board(width, height)

        for i in range(width):
            objects = file.readline().split(" ")
            for j in range(height):
                tile = self._load_tile(objects[j])
                board.set_tile(i, j, tile)

        return board

    def _load_tile(self, file) -> Tile:
        """This method loads a tile from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded tile
        :rtype: Tile
        """

        # assert isinstance(file, file)

        objects = file.split(";")

        letter = objects[0].split(",")
        word_multiplier = int(objects[1])
        letter_multiplier = int(objects[2])

        if letter[0] == "None":
            return Tile(None, word_multiplier, letter_multiplier)
        if letter[2] == "True":
            is_blank = True
        else:
            is_blank = False
        return Tile(Letter(letter[0], int(letter[1]), is_blank), word_multiplier, letter_multiplier)

    def _load_bag_of_letters(self, file) -> BagOfLetters:
        """This method loads a bag of letters from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded bag of letters
        :rtype: BagOfLetters
        """

        # assert isinstance(file, file)

        objects = file.readline().split(" ")

        letters = []

        for letter in objects:
            if letter == "\n":
                continue
            letter = letter.split(",")
            if letter[2] == "True":
                is_blank = True
            else:
                is_blank = False
            letters.append(Letter(letter[0], int(letter[1]), is_blank))

        return BagOfLetters(letters)

    def _load_dictionary(self, file) -> Dictionary:
        """This method loads a dictionary from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded dictionary
        :rtype: Dictionary
        """

        # assert isinstance(file, file)

        objects = file.readline().split(" ")

        path = objects[0] if objects[1] == "custom" else None
        lang = objects[1]

        return Dictionary(path, lang)

    def _load_clock(self, file, players) -> Clock:
        """This method loads a clock from a file

        :param file: The file to read from
        :type file: file
        :param nb_players: The number of players
        :return: The loaded clock
        :rtype: Clock
        """

        # assert isinstance(file, file)

        objects = file.readline().split(" ")
        if objects[0] == "None":
            return None

        timers = []
        times_ms = []

        for i in range(len(players)):

            init_time = int(objects[1])

            if init_time == 0:
                init_time = 1

            timers.append(init_time)

            time_ms = int(objects[3])
            times_ms.append(time_ms)

            if i != len(players) - 1:
                objects = file.readline().split(" ")

        clock = Clock(timers, players)
        for player in players:
            timer = clock.get_timer(player)
            index = players.index(player)
            if times_ms[index] != timers[index] * 1000:
                tmp = timers[index] * 1000 - times_ms[index]

                if tmp < 0:
                    timer.add(-tmp)
                else:
                    timer.reduce(tmp)

        return clock

    def _load_history(self, file, redo=False) -> dict:
        """This method loads a history from a file

        :param file: The file to read from
        :type file: file
        :return: The loaded history
        :rtype: History
        """

        # assert isinstance(file, file)

        size = int(file.readline())

        history = {}

        cpt_index = 0

        for i in range(size):
            line = file.readline()
            objects = line.split(" ")

            playerID = int(objects[1])

            match objects[0]:
                case "WORD_PLACEMENT":
                    word_placed = self._get_dict_of_letters(objects[2])
                    letter_index = []
                    for index in objects[3].split(";"):
                        if index == "":
                            continue
                        letter_index.append(int(index))
                    x = int(objects[4])
                    y = int(objects[5])
                    direction = objects[6].rstrip("\n")
                    action_data = {}
                    action_data["word"] = word_placed
                    action_data["letter_index"] = letter_index
                    action_data["x"] = x
                    action_data["y"] = y
                    action_data["direction"] = direction

                    post_data = file.readline().split(" ")
                    post_action_data = {}
                    post_action_data["elapsed_time"] = int(post_data[1])
                    post_action_data["drawn_letters"] = self._get_dict_of_letters(
                        post_data[2])
                    post_action_data["word_score"] = int(post_data[3])

                case "TRADE_LETTERS":

                    letter_traded = self._get_dict_of_letters(objects[2])

                    action_data = {}
                    action_data["initial_letters"] = letter_traded

                    post_data = file.readline().split(" ")
                    post_action_data = {}
                    post_action_data["elapsed_time"] = int(post_data[1])
                    post_action_data["new_letters"] = self._get_dict_of_letters(
                        post_data[2])

                case "PASS" | "TIMEOUT":
                    action_data = {}

                    post_data = file.readline().split(" ")
                    post_action_data = {}
                    post_action_data["elapsed_time"] = int(post_data[1])

                case "SURRENDER":
                    action_data = {}

                    post_data = file.readline().split(" ")
                    post_action_data = {}
                    post_action_data["elapsed_time"] = int(post_data[1])
                    post_action_data["player_rank"] = int(post_data[2])

            history[cpt_index] = {"playerID": playerID, "action": {
                "action_type": objects[0],  "action_data": action_data}, "post_action_data": post_action_data}

            if redo:
                next_playerID = file.readline().split(" ")[1]
                history[cpt_index]["next_playerID"] = int(next_playerID)

            cpt_index += 1
        return history

    def _get_dict_of_letters(self, objects):
        """This method loads a dictionary of letters from a file

        :param objects: The objects to read from
        :type objects: list
        :return: The loaded dictionary of letters
        :rtype: dict
        """

        assert isinstance(objects, str)

        letters = {}

        objects = objects.split(";")

        cpt_index = 0
        for letter in objects:
            if letter == "":
                continue
            letter = letter.split(",")
            if letter[2] == "True":
                is_blank = True
            else:
                is_blank = False
            letters[cpt_index] = {"letter": letter[0],
                                  "value": int(letter[1]), "blank": is_blank}
            cpt_index += 1

        return letters


####################################################################
########################## Save Functions ##########################
####################################################################


    def _save_game(self, file, game: Game):
        """This method saves a game to a file

        :param file: The file to write to
        :type file: file
        :param game: The game to save
        :type game: Game
        :return: None
        """

        assert isinstance(game, Game)

        file.write("# Players \n")

        file.write(f"{len(game.get_players())} \n")

        for player in game.get_players():
            self._save_player(file, player)

        file.write("# CurrentPlayer \n")

        self._save_player(file, game.get_current_player())

        file.write("# Board \n")

        self._save_board(file, game.get_board())

        file.write("# BagOfLetters \n")

        self._save_bag_of_letters(file, game.get_bag())

        file.write("# Dictionary \n")

        self._save_dictionary(file, game.get_dictionary())

        file.write("# Clock \n")

        self._save_clock(file, game.get_clock(), game.get_players())

        file.write("# HistoryStack \n")

        self._save_history(file, game.get_history().to_dict()[
                           "history_stack"], False)

        file.write("# RedoStack \n")

        self._save_history(file, game.get_history().to_dict()[
                           "redo_stack"], True)

    def _save_player(self, file, player: Player):
        """This method saves a player to a file

        :param file: The file to write to
        :type file: file
        :param player: The player to save
        :type player: Player
        :return: None
        """

        assert isinstance(player, Player)

        id = player.get_id()
        name = player.get_name().replace(" ", "_")
        score = player.get_score()
        nb_skips = player.get_nb_skips()
        surrendered = player.is_surrendered()
        rank = player.get_rank()
        ai = player.get_ai()

        file.write(f"{id} {name} {score} {nb_skips} {surrendered} {rank} ")

        if player.is_ai():

            ai_type = ai.get_type()

            if ai_type == AiType.TACTICAL:
                ai_type = "TACTICAL"
                difficulty = ai.get_options()["difficulty"]
                file.write(f"{ai_type} {difficulty} ")

            elif ai_type == AiType.RANDOM:
                ai_type = "RANDOM"
                file.write(f"{ai_type} ")

        file.write("\n")

        rack = player.get_rack()
        rack_letters = rack.get_letters()

        str_rack = ""

        for letter in rack_letters:
            str_rack += letter.get_letter() + "," + str(letter.get_value()) + \
                "," + str(letter.is_blank()) + " "

        file.write(f"{str_rack}\n")

    def _save_board(self, file, board: Board):
        """This method saves a board to a file

        :param file: The file to write to
        :type file: file
        :param board: The board to save
        :type board: Board
        :return: None
        """

        assert isinstance(board, Board)

        height = board.get_height()
        width = board.get_width()

        file.write(f"{height} {width} \n")

        for i in range(width):
            for j in range(height):
                tile = board.get_tile(i, j)

                if tile.is_empty():
                    letter = "None"
                else:
                    board_letter = tile.get_letter()
                    letter = board_letter.get_letter() + "," + str(board_letter.get_value()) + \
                        "," + str(board_letter.is_blank())

                file.write(
                    f"{letter};{tile.get_word_multiplier()};{tile.get_letter_multiplier()} ")

            file.write("\n")

    def _save_bag_of_letters(self, file, bag_of_letters: BagOfLetters):
        """This method saves a bag of letters to a file

        :param file: The file to write to
        :type file: file
        :param bag_of_letters: The bag of letters to save
        :type bag_of_letters: BagOfLetters
        :return: None
        """

        assert isinstance(bag_of_letters, BagOfLetters)

        letters = bag_of_letters.get_letters()

        str_letters = ""

        for letter in letters:
            str_letters += letter.get_letter() + "," + str(letter.get_value()) + \
                "," + str(letter.is_blank()) + " "

        file.write(f"{str_letters}\n")

    def _save_dictionary(self, file, dictionary: Dictionary):
        """This method saves a dictionary to a file

        :param file: The file to write to
        :type file: file
        :param dictionary: The dictionary to save
        :type dictionary: Dictionary
        :return: None
        """

        assert isinstance(dictionary, Dictionary)

        get_path = dictionary.get_path()
        get_lang = dictionary.get_lang()

        file.write(f"{get_path} {get_lang} \n")

    def _save_history(self, file, histo, redo):
        """This method saves a history to a file

        :param file: The file to write to
        :type file: file
        :param histo: The history to save
        :type histo: History
        :param redo: True if the history is a redo stack, False otherwise
        :type redo: bool
        :return: None
        """

        # assert isinstance(history, History)

        file.write(f"{len(histo)} \n")

        for action in histo:
            match histo[action]["action"]["action_type"]:
                case "WORD_PLACEMENT":
                    self._save_word_placement(file, histo[action])
                case "TRADE_LETTERS":
                    self._save_trade_letters(file, histo[action])
                case "PASS":
                    file.write(
                        "PASS " + str(histo[action]["playerID"]) + " \n")
                    file.write(
                        "POST_ACTION_DATA " + str(histo[action]["post_action_data"]["elapsed_time"]) + " \n")
                case "SURRENDER":
                    file.write("SURRENDER " +
                               str(histo[action]["playerID"]) + " \n")
                    file.write("POST_ACTION_DATA " + str(histo[action]["post_action_data"]["elapsed_time"]) + " " + str(
                        histo[action]["post_action_data"]["player_rank"]) + " \n")
                case "TIMEOUT":
                    file.write(
                        "TIMEOUT " + str(histo[action]["playerID"]) + " \n")
                    file.write(
                        "POST_ACTION_DATA " + str(histo[action]["post_action_data"]["elapsed_time"]) + " \n")

            if redo:
                file.write("NEXT_PLAYERID " +
                           str(histo[action]["next_playerID"]) + " \n")

    def _save_word_placement(self, file, action):
        """This method saves a word placement to a file

        :param file: The file to write to
        :type file: file
        :param action: The action to save
        :type action: str
        :return: None
        """

        # assert isinstance(action, dict)

        # WORD_PLACEMENT 0 A,3,False;R,5,False;T,-8,False 1;2 7 7 VERTICAL
        # POST_ACTION_DATA 4269 Y,3,False;V,2,False;P,6,False -136

        word = action["action"]["action_data"]["word"]
        str_word = ""
        for letter in word:
            str_word += word[letter]["letter"] + "," + \
                str(word[letter]["value"]) + "," + \
                str(word[letter]["blank"]) + ";"

        index = action["action"]["action_data"]["letter_index"]
        str_index = ""
        for i in index:
            str_index += str(i) + ";"

        file.write("WORD_PLACEMENT " + str(action["playerID"]) + " " + str_word + " " + str_index + " " + str(
            action["action"]["action_data"]["x"]) + " " + str(action["action"]["action_data"]["y"]) + " " + action["action"]["action_data"]["direction"] + " \n")

        drawnletters = action["post_action_data"]["drawn_letters"]
        str_drawnletters = ""

        for letter in drawnletters:
            str_drawnletters += drawnletters[letter]["letter"] + "," + str(
                drawnletters[letter]["value"]) + "," + str(drawnletters[letter]["blank"]) + ";"

        file.write("POST_ACTION_DATA " + str(action["post_action_data"]["elapsed_time"]) +
                   " " + str_drawnletters + " " + str(action["post_action_data"]["word_score"]) + " \n")

    def _save_trade_letters(self, file, action):
        """This method saves a trade letters to a file

        :param file: The file to write to
        :type file: file
        :param action: The action to save
        :type action: str
        :return: None
        """

        # assert isinstance(action, dict)

        # TRADE_LETTERS 0 L,-3,False;J,15,False;Q,7,False
        # POST_ACTION_DATA 424242 Z,-10,False;W,4,False;K,5,False

        letters_to_give = action["action"]["action_data"]["initial_letters"]
        str_letters_to_give = ""
        for letter in letters_to_give:
            str_letters_to_give += letters_to_give[letter]["letter"] + "," + str(
                letters_to_give[letter]["value"]) + "," + str(letters_to_give[letter]["blank"]) + ";"

        file.write("TRADE_LETTERS " +
                   str(action["playerID"]) + " " + str_letters_to_give + " \n")

        letters_to_receive = action["post_action_data"]["new_letters"]
        str_letters_to_receive = ""
        for letter in letters_to_receive:
            str_letters_to_receive += letters_to_receive[letter]["letter"] + "," + str(
                letters_to_receive[letter]["value"]) + "," + str(letters_to_receive[letter]["blank"]) + ";"

        file.write("POST_ACTION_DATA " + str(
            action["post_action_data"]["elapsed_time"]) + " " + str_letters_to_receive + " \n")

    def _save_clock(self, file, clock, players):
        """This method saves a clock to a file

        :param file: The file to write to
        :type file: file
        :param clock: The clock to save
        :type clock: Clock
        :return: None
        """

        # assert isinstance(clock, Clock)

        if clock is None:
            file.write("None \n")
            return

        for player in players:
            timer = clock.get_timer(player)

            file.write(str(player.get_id()) + " ")
            file.write(str(timer.get_initial_time() // 1000) + " ")
            file.write(str(timer.get_start_time()) + " ")
            file.write(str(timer.get_remaining_time()) + " ")
            file.write(str(timer.is_running()) + " ")
            file.write("\n")
