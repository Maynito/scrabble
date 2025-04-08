from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.Direction import Direction
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.GameMode.EndType import EndType


class History:
    """This class represents the game history.
    """

    def __init__(self, history_dict: dict = None):
        """Constructor method
        undoStack is a stack that contains the history of the game.
        redoStack is a stack that contains the actions that we undoned and can be redone.

        The history is a stack of tuples -> tuple[int, Action, list[any]]
        Each tuple contains the playerID, the action and the postActionData.
        The playerID is the ID of the player who made the action.
        The action is an Action object that contains the action type and the action data.
        The postActionData is a list that contains the data after the action, the consequences of the action.
        for a word placement, the postActionData contains the elapsed time, the drawn letters and the word score.
        for a trade letters, the postActionData contains the elapsed time and the new letters the player drawn.
        for a pass, the postActionData only contains the elapsed time.
        for a surrender, the postActionData contains the elapsed time and the player rank.
        """
        assert (isinstance(history_dict, dict)
                or history_dict is None), "dict must be a dict or None"

        self._undoStack: list[tuple[int, Action, list[any]]] = []
        self._redoStack: list[tuple[int, Action, list[any], int]] = []
        if history_dict is not None:
            self._history_from_dict(history_dict)


    def isEmptyUndo(self) -> bool:
        """This method checks if the history is empty.

        :return: True if the history is empty, False otherwise
        :rtype: bool
        """
        return len(self._undoStack) == 0

    def isEmptyRedo(self) -> bool:
        """This method checks if the redo stack is empty.

        :return: True if the redo stack is empty, False otherwise
        :rtype: bool
        """
        return len(self._redoStack) == 0

    def _get_last_action(self) -> tuple[int, Action, list[any]]:
        """This method returns the last action from the history.

        :return: the last action from the history
        :rtype: tuple[int, Action, list[any]]
        """
        if self.isEmptyUndo():
            return None
        return self._undoStack[-1]

    def _remove_last_action(self) -> None:
        """This method removes the last action from the history.

        
        """
        if not self.isEmptyUndo():
            self._undoStack.pop()

    def add_word_placement(self, player: Player, word_placement: WordPlacement, drawn_letters: list[Letter],
                           elapsed_time: int, word_score: int) -> None:
        """This method adds a word placement to the history.

        :param player: the player who placed the word
        :type player: Player
        :param word_placement: representation of the word placement
        :type word_placement: WordPlacement
        :param drawn_letters: the letters drawn by the player after the word placement
        :type drawn_letters: list[Letter]
        :param elapsed_time: the time taken by the player to place the word
        :type elapsed_time: int
        :param word_score: the score of the word placed
        :type word_score: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(
            word_placement, WordPlacement), "word_placement must be a WordPlacement object"
        assert isinstance(drawn_letters, list) and all(isinstance(letter, Letter)
                                                       for letter in
                                                       drawn_letters), "drawn_letters must be a list of letters"
        assert isinstance(elapsed_time, int), "elapsed_time must be an int"
        assert isinstance(word_score, int), "word_score must be an int"

        self._redoStack.clear()

        playerID = player.get_id()

        action = Action(ActionType.WORD_PLACEMENT, word_placement)

        postActionData = [elapsed_time, drawn_letters, word_score]

        undo_element = (playerID, action, postActionData)

        self._undoStack.append(undo_element)

    def add_trade_letters(self, player: Player, trade_letter: TradeLetters, newLetters: list[Letter],
                          elapsed_time: int) -> None:
        """This method adds a trade letters to the history.

        :param player: the player who traded the letters
        :type player: Player
        :param trade_letter: representation of the trade letters
        :type trade_letter: TradeLetters
        :param newLetters: the new letters
        :type newLetters: list[Letter]
        :param elapsed_time: the time taken by the player to trade the letters
        :type elapsed_time: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(
            trade_letter, TradeLetters), "trade_letter must be a TradeLetters object"
        assert isinstance(newLetters, list), "newLetters must be a list"
        assert isinstance(elapsed_time, int), "elapsed_time must be an int"

        self._redoStack.clear()

        playerID = player.get_id()

        action = Action(ActionType.TRADE_LETTERS, trade_letter)

        postActionData = [elapsed_time, newLetters]

        undo_element = (playerID, action, postActionData)

        self._undoStack.append(undo_element)

    def add_pass(self, player: Player, elapsed_time: int) -> None:
        """This method adds a pass to the history.

        :param player: the player who passed
        :type player: Player
        :param elapsed_time: the time taken by the player to pass
        :type elapsed_time: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(elapsed_time, int), "elapsed_time must be an int"

        self._redoStack.clear()

        playerID = player.get_id()
        
        action = Action(ActionType.PASS)

        postActionData = [elapsed_time]

        undo_element = (playerID, action, postActionData)

        self._undoStack.append(undo_element)

    def add_surrender(self, player: Player, elapsed_time: int) -> None:
        """This method adds a surrender to the history.

        :param player: the player who surrendered
        :type player: Player
        :param elapsed_time: the time taken by the player to surrender
        :type elapsed_time: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(elapsed_time, int), "elapsed_time must be an int"

        self._redoStack.clear()

        playerID = player.get_id()

        action = Action(ActionType.SURRENDER)

        player_rank = player.get_rank()

        postActionData = [elapsed_time, player_rank]

        undo_element = (playerID, action, postActionData)

        self._undoStack.append(undo_element)

    def add_timeout(self, player: Player, elapsed_time: int) -> None:
        """This method adds a timeout to the history.

        :param player: the player who timed out
        :type player: Player
        :param elapsed_time: the time taken by the player to timeout
        :type elapsed_time: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(elapsed_time, int), "elapsed_time must be an int"

        self._redoStack.clear()

        playerID = player.get_id()

        action = Action(ActionType.TIMEOUT)

        postActionData = [elapsed_time]

        undo_element = (playerID, action, postActionData)

        self._undoStack.append(undo_element)
        
    def add_end_game(self, players : list[Player], endType : EndType ) -> None:
        """This method adds an end game to the history.
        
        :param players: the players of the game
        :type players: list[Player]
        :param endType: the type of end game
        :type endType: EndType
        :return: None
        """
        assert isinstance(players, list), "players must be a list"
        assert all(isinstance(player, Player) for player in players), "players must be a list of Player objects"
        assert isinstance(endType, EndType), "endType must be an EndType object"
        assert endType != EndType.NOT_ENDED, "the game must be ended"

        self._redoStack.clear()

        action = Action(ActionType.END_GAME, None)
            
        postActionData = [endType]
        
        tuple = (-1, action, postActionData)
        self._undoStack.append(tuple)

    def to_dict(self) -> dict:
        """This method returns the history as a dictionary.

        :return: the history as a dictionary
        :rtype: dict

        Structure of the returned dictionary::

            {
                "undo_stack": {
                    "index": {
                        "playerID": int,
                        "action": {
                            "action_type": str,
                            "action_data": dict, # Specific structure depends on action_type
                        },
                        "post_action_data": {
                            "elapsed_time": int,
                            # ... other potential common fields
                        }
                    },
                    # ... more entries indexed by integers
                },
                "redo_stack": {
                    "index": {
                        "playerID": int,
                        "action": {
                            "action_type": str,
                            "action_data": dict, # Specific structure depends on action_type
                        },
                        "post_action_data": {
                            "elapsed_time": int,
                            # ... other potential common fields
                        },
                        "next_playerID": int  # Specific to redo stack items
                    },
                    # ... more entries indexed by integers
                }
            }

        Detailed structure for each action type:

        - `WORD_PLACEMENT`:

            - `action_data`::

                  {
                      "word": {index: {"letter": str, "value": int}},
                      "letter_index": list[int],
                      "x": int,
                      "y": int,
                      "direction": str
                  }

            - `post_action_data`::

                  {
                      "drawn_letters": {index: {"letter": str, "value": int}},
                      "word_score": int,
                      "elapsed_time": int # Make sure common fields are present
                  }

        - `TRADE_LETTERS`:

            - `action_data`::

                  {
                      "initial_letters": {index: {"letter": str, "value": int}}
                  }

            - `post_action_data`::

                  {
                      "new_letters": {index: {"letter": str, "value": int}},
                      "elapsed_time": int # Make sure common fields are present
                  }

        - `SURRENDER`:

            - `action_data`: Typically empty or None.
            - `post_action_data`::

                  {
                      "player_rank": int,
                      "elapsed_time": int # Make sure common fields are present
                  }

        - `PASS` and `TIMEOUT`:

            - `action_data`: Typically empty or None.
            - `post_action_data`::

                  {
                      "elapsed_time": int
                  }

        """

        history_dict = {}
        history_dict["undo_stack"] = {}
        history_dict["redo_stack"] = {}

        for i in range(len(self._undoStack)):

            action = self._undoStack[i][1]
            actionType = action.get_action_type()
            actionData = action.get_action_data()
            postActionData = self._undoStack[i][2]

            history_dict["undo_stack"][i] = {}
            history_dict["undo_stack"][i]["playerID"] = self._undoStack[i][0]
            history_dict["undo_stack"][i]["action"] = {}
            history_dict["undo_stack"][i]["action"]["action_type"]= actionType.name
            history_dict["undo_stack"][i]["action"]["action_data"] = {}
            history_dict["undo_stack"][i]["post_action_data"] = {}
            history_dict["undo_stack"][i]["post_action_data"]["elapsed_time"] = postActionData[0]

            if actionType == ActionType.WORD_PLACEMENT:
                history_dict["undo_stack"][i]["action"]["action_data"]["word"] = self._list_letter_to_dict(actionData.get_word())
                history_dict["undo_stack"][i]["action"]["action_data"]["letter_index"] = actionData.get_player_letters_index()
                history_dict["undo_stack"][i]["action"]["action_data"]["x"] = actionData.get_x()
                history_dict["undo_stack"][i]["action"]["action_data"]["y"] = actionData.get_y()
                history_dict["undo_stack"][i]["action"]["action_data"]["direction"] = actionData.get_direction().name
                history_dict["undo_stack"][i]["post_action_data"]["drawn_letters"] = self._list_letter_to_dict(postActionData[1])
                history_dict["undo_stack"][i]["post_action_data"]["word_score"] = postActionData[2]
                history_dict

            elif actionType == ActionType.TRADE_LETTERS:
                history_dict["undo_stack"][i]["action"]["action_data"]["initial_letters"] = self._list_letter_to_dict(
                    actionData.get_letters())
                history_dict["undo_stack"][i]["post_action_data"]["new_letters"] = self._list_letter_to_dict(
                    postActionData[1])

            elif actionType == ActionType.SURRENDER:
                history_dict["undo_stack"][i]["post_action_data"]["player_rank"] = postActionData[1]
                
            elif actionType == ActionType.END_GAME:
                pass # No action data for END_GAME in undo stack
            

        for i in range(len(self._redoStack)):

            action = self._redoStack[i][1]
            actionType = action.get_action_type()
            actionData = action.get_action_data()
            postActionData = self._redoStack[i][2]

            history_dict["redo_stack"][i] = {}
            history_dict["redo_stack"][i]["playerID"] = self._redoStack[i][0]
            history_dict["redo_stack"][i]["action"] = {}
            history_dict["redo_stack"][i]["action"]["action_type"] = actionType.name
            history_dict["redo_stack"][i]["action"]["action_data"] = {}
            history_dict["redo_stack"][i]["post_action_data"] = {}
            history_dict["redo_stack"][i]["post_action_data"]["elapsed_time"] = postActionData[0]
            history_dict["redo_stack"][i]["next_playerID"] = self._redoStack[i][3]
            if actionType == ActionType.WORD_PLACEMENT:
                history_dict["redo_stack"][i]["action"]["action_data"]["word"] = self._list_letter_to_dict(
                    actionData.get_word())
                history_dict["redo_stack"][i]["action"]["action_data"]["letter_index"] = actionData.get_player_letters_index()
                history_dict["redo_stack"][i]["action"]["action_data"]["x"] = actionData.get_x()
                history_dict["redo_stack"][i]["action"]["action_data"]["y"] = actionData.get_y()
                history_dict["redo_stack"][i]["action"]["action_data"]["direction"] = actionData.get_direction(
                ).name
                history_dict["redo_stack"][i]["post_action_data"]["drawn_letters"] = self._list_letter_to_dict(
                    postActionData[1])
                history_dict["redo_stack"][i]["post_action_data"]["word_score"] = postActionData[2]

            elif actionType == ActionType.TRADE_LETTERS:
                history_dict["redo_stack"][i]["action"]["action_data"]["initial_letters"] = self._list_letter_to_dict(
                    actionData.get_letters())
                history_dict["redo_stack"][i]["post_action_data"]["new_letters"] = self._list_letter_to_dict(
                    postActionData[1])

            elif actionType == ActionType.SURRENDER:
                history_dict["redo_stack"][i]["post_action_data"]["player_rank"] = postActionData[1]
                history_dict["redo_stack"][i]["post_action_data"]["player_rank"] = postActionData[1]
                
            elif actionType == ActionType.END_GAME:
                history_dict["redo_stack"][i]["post_action_data"]["endType"] = postActionData[0].name

        return history_dict

    def _list_letter_to_dict(self, list_letter: list[Letter]) -> dict:
        """This method converts a list of letters to a dict.
        :param list_letter: the list of letters to convert
        :type list_letter: list[Letter]
        :return: the list of letters as a dict
        :rtype: dict
        """

        assert isinstance(list_letter, list), "list must be a list"
        assert all(isinstance(letter, Letter)
                   for letter in list_letter), "list must be a list of Letter objects"

        dict = {}
        for i in range(len(list_letter)):
            dict[i] = {}
            dict[i]["letter"] = list_letter[i].get_letter()
            dict[i]["value"] = list_letter[i].get_value()
            dict[i]["blank"] = list_letter[i].is_blank()
        return dict

    def _list_letter_from_dict(self, dic: dict) -> list[Letter]:
        """This method converts a dict to a list of letters.
        :param dic: the dict to convert
        :type dic: dict
        :return: the list of letters
        :rtype: list[Letter]
        """
        assert isinstance(dic, dict), "dic must be a dict"

        letters = []
        for key in dic:
            letter = dic[key]["letter"]
            value = dic[key]["value"]
            blank = dic[key]["blank"]
            letters.append(Letter(letter, value, blank))
        return letters

    def _history_from_dict(self, dic: dict) -> None:
        """This method creates a history from a dictionary.

        :param dic: the dictionary to convert
        :type dic: hdict
        
        """
        assert isinstance(dic, dict), "dic must be a dict"

        dicts = ["undo_stack", "redo_stack"]

        for d in dicts:
            for key in dic[d]:
                playerID = dic[d][key]["playerID"]
                actionType = dic[d][key]["action"]["action_type"]
                actionData = dic[d][key]["action"]["action_data"]
                postActionData = dic[d][key]["post_action_data"]
                if d == "redo_stack":
                    next_playerID = dic[d][key]["next_playerID"]

                if actionType == ActionType.WORD_PLACEMENT.name:
                    word = self._list_letter_from_dict(actionData["word"])
                    letter_index = actionData["letter_index"]
                    x = actionData["x"]
                    y = actionData["y"]
                    direction = Direction[actionData["direction"]]
                    drawn_letters = self._list_letter_from_dict(
                        postActionData["drawn_letters"])
                    elapsed_time = postActionData["elapsed_time"]
                    word_score = postActionData["word_score"]
                    wordPlacement = WordPlacement(
                        word, letter_index, x, y, direction)

                    action = Action(ActionType.WORD_PLACEMENT, wordPlacement)
                    postActionData = [elapsed_time, drawn_letters, word_score]

                elif actionType == ActionType.TRADE_LETTERS.name:
                    initial_letters = self._list_letter_from_dict(
                        actionData["initial_letters"])
                    new_letters = self._list_letter_from_dict(
                        postActionData["new_letters"])
                    elapsed_time = postActionData["elapsed_time"]
                    tradeLetters = TradeLetters(initial_letters)

                    action = Action(ActionType.TRADE_LETTERS, tradeLetters)
                    postActionData = [elapsed_time, new_letters]

                elif actionType == ActionType.SURRENDER.name:
                    player_rank = postActionData["player_rank"]
                    elapsed_time = postActionData["elapsed_time"]
                    action = Action(ActionType.SURRENDER)
                    postActionData = [elapsed_time, player_rank]
                
                elif actionType == ActionType.END_GAME.name:
                    action = Action(ActionType.END_GAME, None)
                    postActionData = [EndType[actionData["endType"]]]

                else:
                    action = Action(ActionType[actionType])
                    elapsed_time = postActionData["elapsed_time"]
                    postActionData = [elapsed_time]

                if d == "redo_stack":
                    redo_element = (playerID, action, postActionData, next_playerID)
                    self._redoStack.append(redo_element)
                else:
                    undo_element = (playerID, action, postActionData)
                    self._undoStack.append(undo_element)

    def undo(self, game: 'Game') -> None:
        """This method undoes the last action.
        It updates the game and the player, but does not "play" the player.

        :param game: the game to update
        :type game: Game

        
        """
        # assert isinstance(game, Game), "game must be a Game object"

        if self.isEmptyUndo():
            return

        playerID, action, postActionData = self._undoStack.pop()

        current_playerID = game.get_current_player().get_id()

        self._redoStack.append(
            (playerID, action, postActionData, current_playerID))

        if playerID != -1:
            player = game.get_player_by_id(playerID)
            game.set_current_player(player)
            
            elapsed_time = postActionData[0]
            if game.is_blitz():
                clock = game.get_clock()
                player_clock = clock.get_timer(player)
                player_clock.add(elapsed_time)

        if action.get_action_type() == ActionType.WORD_PLACEMENT:
            word_placement = action.get_action_data()
            drawn_letters = postActionData[1]
            word_score = postActionData[2]
            self._undo_word_placement(
                game, player, word_placement, drawn_letters, word_score)
            return

        elif action.get_action_type() == ActionType.TRADE_LETTERS:
            trade_letters = action.get_action_data()
            new_letters = postActionData[1]
            self._undo_trade_letters(game, player, trade_letters, new_letters)
            return

        elif action.get_action_type() == ActionType.PASS:
            self._undo_pass(player)
            return

        elif action.get_action_type() == ActionType.SURRENDER:
            self._undo_surrender(player)
            return
        
        elif action.get_action_type() == ActionType.END_GAME:
            players = game.get_players()
            endType = postActionData[0]
            self._undo_end_game(game, players, endType)
            return
        

    def _undo_word_placement(self, game : 'Game', player : Player, word_placement : WordPlacement, drawn_letters : list[Letter], word_score : int) -> None:
        """This method undoes a word placement.

        :param game: the game to update
        :type game: Game
        :param player: the player to update
        :type player: Player
        :param word_placement: the word placement to undo
        :type word_placement: WordPlacement
        :param drawn_letters: the letters drawn by the player after the word placement
        :type drawn_letters: list[Letter]
        :param word_score: the score of the word placed
        :type word_score: int
        
        """

        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(
            word_placement, WordPlacement), "word_placement must be a WordPlacement object"
        assert isinstance(drawn_letters, list) and all(isinstance(letter, Letter)
                                                       for letter in
                                                       drawn_letters), "drawn_letters must be a list of letters"
        assert isinstance(word_score, int), "word_score must be an int"

        rack = player.get_rack()
        bag = game.get_bag()
        board = game.get_board()
        x, y, direction, word, letter_index = word_placement.get_x(), word_placement.get_y(
        ), word_placement.get_direction(), word_placement.get_word(), word_placement.get_player_letters_index()

        for letter in drawn_letters:
            rack.remove(letter)
            bag.add(letter)

        if direction == Direction.HORIZONTAL:
            for i in letter_index:
                letter = word[i]
                rack.add(letter)
                board.fill_tile(x + i, y, None)
        elif direction == Direction.VERTICAL:
            for i in letter_index:
                letter = word[i]
                rack.add(letter)
                board.fill_tile(x, y + i, None)

        player.set_score(player.get_score() - word_score)

    def _undo_trade_letters(self, game : 'Game', player : Player, trade_letters : TradeLetters, new_letters : list[Letter]) -> None:
        """This method undoes a trade letters.

        :param game: the game to update
        :type game: Game
        :param player: the player to update
        :type player: Player
        :param trade_letters: the trade letters to undo
        :type trade_letters: TradeLetters
        :param new_letters: the new letters
        :type new_letters: list[Letter]
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(
            trade_letters, TradeLetters), "trade_letters must be a TradeLetters object"
        assert isinstance(new_letters, list) and all(isinstance(letter, Letter)
                                                     for letter in new_letters), "new_letters must be a list of letters"

        rack = player.get_rack()
        bag = game.get_bag()
        traded_letters = trade_letters.get_letters()

        for letter in new_letters:
            rack.remove(letter)
            bag.add(letter)

        for letter in traded_letters:
            rack.add(letter)
            bag.remove(letter)

    def _undo_pass(self, player: Player) -> None:
        """This method undoes a pass.

        :param player: the player to update
        :type player: Player
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        player.reduce_nb_skips()

    def _undo_surrender(self, player: Player) -> None:
        """This method undoes a surrender.

        :param player: the player to update
        :type player: Player
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        player.set_rank(-1)
        player.set_surrendered(False)
        
    def _undo_end_game(self, game : 'Game', players : list[Player], endType : EndType) -> None:
        """This method undoes an end game.
        
        :param players: the players of the game
        :type players: list[Player]
        :param endType: the type of end game
        :type endType: EndType
        :return: None
        """
        assert isinstance(players, list), "players must be a list"
        assert all(isinstance(player, Player) for player in players), "players must be a list of Player objects"
        assert isinstance(endType, EndType), "endType must be an EndType object"
        assert endType != EndType.NOT_ENDED, "the game must be ended"
        
        for player in players:
            rack = player.get_rack()
            score = player.get_score()
            for letter in rack.get_letters():
                score += letter.get_value()
            player.set_score(score)
        
        game.set_end(EndType.NOT_ENDED)


    def redo(self, game: 'Game') -> None:
        """This method redoes the last action.
        It updates the game and the player, but does not "play" the player.

        :param game: the game to update
        :type game: Game

        
        """

        if self.isEmptyRedo():
            return

        playerID, action, postActionData, next_playerID = self._redoStack.pop()

        self._undoStack.append((playerID, action, postActionData))

        if playerID != -1:
            player = game.get_player_by_id(playerID)

            game.set_current_player_by_id(next_playerID)

            elapsed_time = postActionData[0]
            if game.is_blitz():
                clock = game.get_clock()
                player_clock = clock.get_timer(player)
                player_clock.reduce(elapsed_time)

        if (action.get_action_type() == ActionType.WORD_PLACEMENT):
            word_placement = action.get_action_data()
            drawn_letters = postActionData[1]
            word_score = postActionData[2]
            self._redo_word_placement(
                game, player, word_placement, drawn_letters, word_score)
            return

        elif (action.get_action_type() == ActionType.TRADE_LETTERS):
            trade_letters = action.get_action_data()
            new_letters = postActionData[1]
            self._redo_trade_letters(game, player, trade_letters, new_letters)
            return

        elif (action.get_action_type() == ActionType.PASS):
            self._redo_pass(player)
            return

        elif (action.get_action_type() == ActionType.SURRENDER):
            rank = postActionData[1]
            self._redo_surrender(player, rank)
            return
        
        elif (action.get_action_type() == ActionType.END_GAME):
            players = game.get_players()
            endType = postActionData[0]
            self._redo_end_game(game, players, endType)
            return

    def _redo_word_placement(self, game, player: Player, word_placement: WordPlacement, drawn_letters: list[Letter],
                             word_score: int) -> None:
        """This method redoes a word placement.

        :param game: the game to update
        :type game: Game
        :param player: the player to update
        :type player: Player
        :param word_placement: the word placement to redo
        :type word_placement: WordPlacement
        :param drawn_letters: the letters drawn by the player after the word placement
        :type drawn_letters: list[Letter]
        :param word_score: the score of the word placed
        :type word_score: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(
            word_placement, WordPlacement), "word_placement must be a WordPlacement object"
        assert isinstance(drawn_letters, list) and all(isinstance(letter, Letter)
                                                       for letter in
                                                       drawn_letters), "drawn_letters must be a list of letters"
        assert isinstance(word_score, int), "word_score must be an int"

        rack = player.get_rack()
        bag = game.get_bag()
        board = game.get_board()
        x, y, direction, word, letter_index = word_placement.get_x(), word_placement.get_y(
        ), word_placement.get_direction(), word_placement.get_word(), word_placement.get_player_letters_index()

        for letter in drawn_letters:
            rack.add(letter)
            bag.remove(letter)

        if direction == Direction.HORIZONTAL:
            for i in letter_index:
                letter = word[i]
                rack.remove(letter)
                board.fill_tile(x + i, y, letter)
        elif direction == Direction.VERTICAL:
            for i in letter_index:
                letter = word[i]
                rack.remove(letter)
                board.fill_tile(x, y + i, letter)

        player.set_score(player.get_score() + word_score)

    def _redo_trade_letters(self, game, player: Player, trade_letters: TradeLetters, new_letters: list[Letter]) -> None:
        """This method redoes a trade letters.

        :param game: the game to update
        :type game: Game
        :param player: the player to update
        :type player: Player
        :param trade_letters: the trade letters to redo
        :type trade_letters: TradeLetters
        :param new_letters: the new letters
        :type new_letters: list[Letter]
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(
            trade_letters, TradeLetters), "trade_letters must be a TradeLetters object"
        assert isinstance(new_letters, list) and all(isinstance(letter, Letter)
                                                     for letter in new_letters), "new_letters must be a list of letters"

        rack = player.get_rack()
        bag = game.get_bag()
        traded_letters = trade_letters.get_letters()

        for letter in new_letters:
            rack.add(letter)
            bag.remove(letter)

        for letter in traded_letters:
            rack.remove(letter)
            bag.add(letter)

    def _redo_pass(self, player: Player) -> None:
        """This method redoes a pass.

        :param player: the player to update
        :type player: Player
        
        """
        assert isinstance(player, Player), "player must be a Player object"

        player.add_nb_skips()

    def _redo_surrender(self, player: Player, rank: int) -> None:
        """This method redoes a surrender.

        :param player: the player to update
        :type player: Player
        :param rank: the rank of the player
        :type rank: int
        
        """
        assert isinstance(player, Player), "player must be a Player object"
        assert isinstance(rank, int), "rank must be an int"

        player.set_rank(rank)
        player.set_surrendered(True)
        
    def _redo_end_game(self, game : 'Game', players : list[Player], endType : EndType) -> None:
        """This method redoes an end game.
        
        :param players: the players of the game
        :type players: list[Player]
        :param endType: the type of end game
        :type endType: EndType
        :return: None
        """
        assert isinstance(players, list), "players must be a list"
        assert all(isinstance(player, Player) for player in players), "players must be a list of Player objects"
        assert isinstance(endType, EndType), "endType must be an EndType object"
        assert endType != EndType.NOT_ENDED, "the game must be ended"

        for player in players:
            rack = player.get_rack()
            score = player.get_score()
            for letter in rack.get_letters():
                score -= letter.get_value()
            player.set_score(score)
            
        game.set_end(endType)

    def __str__(self):
        msg = "History(" + "\n"
        msg += "  undoStack=\n"
        str_undostack = []
        for id, action, postActionData in self._undoStack:
            sub_str = '('
            sub_str += str(id) + ', '
            sub_str += str(action) + ', '

            str_postActionData = []
            for x in postActionData:
                if isinstance(x, list):
                    sub_sub_str = '[' + ", ".join(str(y) for y in x) + ']'
                else:
                    sub_sub_str = str(x)
                str_postActionData.append(sub_sub_str)

            sub_str += '[' + ", ".join(str_postActionData) + ']'
            str_undostack.append(sub_str)

        msg += str(str_undostack) + "\n"

        msg += "  redoStack=\n"
        str_redostack = []
        for id, action, postActionData, next_id in self._redoStack:
            sub_str = '('
            sub_str += str(id) + ', '
            sub_str += str(action) + ', '

            str_postActionData = []
            for x in postActionData:
                if isinstance(x, list):
                    sub_sub_str = '[' + ", ".join(str(y) for y in x) + ']'
                else:
                    sub_sub_str = str(x)
                str_postActionData.append(sub_sub_str)

            sub_str += '[' + ", ".join(str_postActionData) + ']'

            sub_str += ', '

            sub_str += str(next_id) + ')'
            str_redostack.append(sub_str)

        msg += str(str_redostack) + "\n"
        msg += ")"
        return msg

    def __eq__(self, other):
        if isinstance(other, History):
            if len(self._undoStack) != len(other._undoStack):
                return False

            for i in range(len(self._undoStack)):
                if self._undoStack[i] != other._undoStack[i]:
                    return False

            if len(self._redoStack) != len(other._redoStack):
                return False

            for i in range(len(self._redoStack)):
                if self._redoStack[i] != other._redoStack[i]:
                    return False

            return True

        return False

    def __ne__(self, other):
        return not self.__eq__(other)
