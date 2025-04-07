import os
from threading import Thread
from time import sleep

from docutils.utils.math.latex2mathml import letters

from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Controller.Controller import Controller
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Model.Game import Game
from scrabble.Model.Letter import Letter
from scrabble.Model.Tile import Tile
from scrabble.Model.Action.Action import Action
from scrabble.Model.Action.ActionType import ActionType
from scrabble.Model.Action.WordPlacement import WordPlacement
from scrabble.Model.Action.TradeLetters import TradeLetters
from scrabble.Model.Action.Direction import Direction


from scrabble.services.Logger import Logger
from scrabble.services.GlobalSettings import GlobalSettings

from scrabble.Communication.Communication import Communication

TEST_PATH = os.path.dirname(os.path.realpath(__file__))
RESOURCES_DIR = os.path.join(TEST_PATH, "resources")


def test_request_start_game_classic_game_mode():
    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    # Test nb_players

    def _test_nb_players(nb_players):
        start_game = StartGame(nb_players=nb_players)
        request = Request(RequestType.START_GAME, start_game)
        communication.send_request(request)
        response = communication.receive_response()
        assert response.get_type() == ResponseType.GAME
        game = response.get_response()
        assert game.get_nb_players() == nb_players

    _test_nb_players(1)
    _test_nb_players(2)
    _test_nb_players(3)
    _test_nb_players(4)

    def _test_player_names(player_names):
        start_game = StartGame(nb_players=len(player_names), player_names=player_names)
        request = Request(RequestType.START_GAME, start_game)
        communication.send_request(request)
        response = communication.receive_response()
        assert response.get_type() == ResponseType.GAME
        game = response.get_response()
        for i, name in enumerate(player_names):
            assert game.get_players()[i].get_name() == name

    _test_player_names(["Alice"])
    _test_player_names(["Alice", "Bob"])
    _test_player_names(["Alice", "Bob", "Charlie"])
    _test_player_names(["Alice", "Bob", "Charlie", "David"])

    def _test_game_language(language):
        start_game = StartGame(game_language=language)
        request = Request(RequestType.START_GAME, start_game)
        communication.send_request(request)
        response = communication.receive_response()
        assert response.get_type() == ResponseType.GAME
        game = response.get_response()
        assert game.get_dictionary().get_lang() == language

    _test_game_language("en")
    _test_game_language("fr")

    def _test_blitz(blitz):
        start_game = StartGame(blitz=blitz)
        request = Request(RequestType.START_GAME, start_game)
        communication.send_request(request)
        response = communication.receive_response()
        assert response.get_type() == ResponseType.GAME
        game = response.get_response()
        assert game.is_blitz() == blitz

    _test_blitz(True)
    _test_blitz(False)

    def _test_blitz_time(blitz_time: list[int]):
        start_game = StartGame(blitz=True, blitz_time=blitz_time, nb_players=len(blitz_time))
        request = Request(RequestType.START_GAME, start_game)
        communication.send_request(request)
        response = communication.receive_response()
        assert response.get_type() == ResponseType.GAME
        game = response.get_response()
        for i, player in enumerate(game.get_players()):
            timer = game.get_clock().get_timer(player)
            assert timer.get_initial_time() == blitz_time[i] * 1000  # in milliseconds

    _test_blitz_time([10])
    _test_blitz_time([10, 20])
    _test_blitz_time([10, 20, 30])
    _test_blitz_time([10, 20, 30, 40])

    # Test custom dictionary
    test1_path = os.path.join(RESOURCES_DIR, "dictionaries", "test1.txt")
    start_game = StartGame(dictionary_path=test1_path)
    request = Request(RequestType.START_GAME, start_game)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    assert game.get_dictionary().get_dict() == {'DUMMY': True, 'FRANCK': True, 'GAMBLE': True, 'SAUSAGE': True}
    assert game.get_dictionary().get_lang() == "custom"
    assert game.get_dictionary().is_custom()
    assert game.get_dictionary().get_path() == test1_path

    # Test bag fr
    data = [
        ('?', 2, 0),
        ('E', 15, 1),
        ('A', 9, 1),
        ('I', 8, 1),
        ('N', 6, 1),
        ('O', 6, 1),
        ('R', 6, 1),
        ('S', 6, 1),
        ('T', 6, 1),
        ('U', 6, 1),
        ('L', 5, 1),
        ('D', 3, 2),
        ('G', 2, 2),
        ('M', 3, 2),
        ('B', 2, 3),
        ('C', 2, 3),
        ('P', 2, 3),
        ('F', 2, 4),
        ('H', 2, 4),
        ('V', 2, 4),
        ('J', 1, 8),
        ('Q', 1, 8),
        ('K', 1, 10),
        ('W', 1, 10),
        ('X', 1, 10),
        ('Y', 1, 10),
        ('Z', 1, 10)
    ]

    start_game = StartGame(game_language="fr")
    request = Request(RequestType.START_GAME, start_game)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    bag = game.get_bag()
    letters = bag.get_letters()
    letters += game.get_players()[0].get_rack().get_letters()
    letters += game.get_players()[1].get_rack().get_letters()
    assert len(letters) == 102

    for letter_str, count, value in data:
        letter = Letter(letter_str, value, letter_str == "?")
        assert letters.count(letter) == count

    # Test bag en

    data = [
        ('?', 2, 0),
        ('E', 12, 1),
        ('A', 9, 1),
        ('I', 9, 1),
        ('O', 8, 1),
        ('R', 6, 1),
        ('N', 6, 1),
        ('T', 6, 1),
        ('L', 4, 1),
        ('S', 4, 1),
        ('U', 4, 1),
        ('D', 4, 2),
        ('G', 3, 2),
        ('B', 2, 3),
        ('C', 2, 3),
        ('M', 2, 3),
        ('P', 2, 3),
        ('F', 2, 4),
        ('H', 2, 4),
        ('V', 2, 4),
        ('W', 2, 4),
        ('Y', 2, 4),
        ('K', 1, 5),
        ('J', 1, 8),
        ('X', 1, 8),
        ('Q', 1, 10),
        ('Z', 1, 10)
    ]

    start_game = StartGame(game_language="en")
    request = Request(RequestType.START_GAME, start_game)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    bag = game.get_bag()
    letters = bag.get_letters()
    letters += game.get_players()[0].get_rack().get_letters()
    letters += game.get_players()[1].get_rack().get_letters()

    assert len(letters) == 100
    for letter_str, count, value in data:
        letter = Letter(letter_str, value, letter_str == "?")
        assert letters.count(letter) == count



    # Test Board
    board = game.get_board()

    board_str = [
        ['3W', '--', '--', '2L', '--', '--', '--', '3W', '--', '--', '--', '2L', '--', '--', '3W'],
        ['--', '2W', '--', '--', '--', '3L', '--', '--', '--', '3L', '--', '--', '--', '2W', '--'],
        ['--', '--', '2W', '--', '--', '--', '2L', '--', '2L', '--', '--', '--', '2W', '--', '--'],
        ['2L', '--', '--', '2W', '--', '--', '--', '2L', '--', '--', '--', '2W', '--', '--', '2L'],
        ['--', '--', '--', '--', '2W', '--', '--', '--', '--', '--', '2W', '--', '--', '--', '--'],
        ['--', '3L', '--', '--', '--', '3L', '--', '--', '--', '3L', '--', '--', '--', '3L', '--'],
        ['--', '--', '2L', '--', '--', '--', '2L', '--', '2L', '--', '--', '--', '2L', '--', '--'],
        ['3W', '--', '--', '2L', '--', '--', '--', '2W', '--', '--', '--', '2L', '--', '--', '3W'],
        ['--', '--', '2L', '--', '--', '--', '2L', '--', '2L', '--', '--', '--', '2L', '--', '--'],
        ['--', '3L', '--', '--', '--', '3L', '--', '--', '--', '3L', '--', '--', '--', '3L', '--'],
        ['--', '--', '--', '--', '2W', '--', '--', '--', '--', '--', '2W', '--', '--', '--', '--'],
        ['2L', '--', '--', '2W', '--', '--', '--', '2L', '--', '--', '--', '2W', '--', '--', '2L'],
        ['--', '--', '2W', '--', '--', '--', '2L', '--', '2L', '--', '--', '--', '2W', '--', '--'],
        ['--', '2W', '--', '--', '--', '3L', '--', '--', '--', '3L', '--', '--', '--', '2W', '--'],
        ['3W', '--', '--', '2L', '--', '--', '--', '3W', '--', '--', '--', '2L', '--', '--', '3W'],
    ]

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

    for i in range(15):
        for j in range(15):
            assert board.get_tile(i, j) == _get_tile_from_board_str(i, j)


    # test history
    history = game.get_history()
    assert history.isEmptyUndo() == True
    assert history.isEmptyRedo() == True





def test_request_change_name():
    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    request = Request(RequestType.START_GAME,
                      StartGame(nb_players=3, player_names=["Alice", "Bob", "Charlie"], blitz=True))
    communication.send_request(request)

    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    assert game.get_players()[0].get_name() == "Alice"
    assert game.get_players()[1].get_name() == "Bob"
    assert game.get_players()[2].get_name() == "Charlie"

    # Test successful name change
    expected_game = game.get_copy()
    expected_game.get_players()[0].set_name("Zoe")

    request = Request(RequestType.CHANGE_NAME, ChangeName(0, "Zoe"))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    assert game == expected_game

    # Test successful name change but not for the current player
    expected_game = game.get_copy()
    expected_game.get_players()[2].set_name("David")

    request = Request(RequestType.CHANGE_NAME, ChangeName(2, "David"))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    assert game == expected_game

    # Test name conflict
    request = ChangeName(1, "David")
    communication.send_request(Request(RequestType.CHANGE_NAME, request))
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    assert response.get_response().get_exception_code() == ExceptionCode.NAME_ALREADY_USED

    # Test invalid player id
    request = ChangeName(3, "John")
    communication.send_request(Request(RequestType.CHANGE_NAME, request))
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    assert response.get_response().get_exception_code() == ExceptionCode.INVALID_ID

    # Test invalid name by too long
    request = ChangeName(0, "A" * 100)
    communication.send_request(Request(RequestType.CHANGE_NAME, request))
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    assert response.get_response().get_exception_code() == ExceptionCode.NAME_TOO_LONG
    
def test_blitz():
    # Test blitz mode
    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    request = Request(RequestType.START_GAME, StartGame(nb_players=3, blitz=True, blitz_time=[100, 1, 5]))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()

    player1 = game.get_players()[0]
    player2 = game.get_players()[1]
    player3 = game.get_players()[2]

    clock_player1 = game.get_clock().get_timer(player1)
    clock_player2 = game.get_clock().get_timer(player2)
    clock_player3 = game.get_clock().get_timer(player3)

    assert game.is_blitz() == True

    assert clock_player1.get_initial_time() == 100 * 1000  # in milliseconds
    assert clock_player2.get_initial_time() == 1 * 1000  # in milliseconds
    assert clock_player3.get_initial_time() == 5 * 1000  # in milliseconds

    assert clock_player1.is_running()
    assert not clock_player2.is_running()
    assert clock_player2.get_remaining_time() == clock_player2.get_initial_time()
    assert not clock_player3.is_running()
    assert clock_player3.get_remaining_time() == clock_player3.get_initial_time()

    
    sleep(1) # player1 simulate 1 second of play

    assert clock_player1.get_elapsed_time() >= 1000 # 1 sec


    action = Action(ActionType.PASS)
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()

    clock_player1 = game.get_clock().get_timer(player1)
    clock_player2 = game.get_clock().get_timer(player2)
    clock_player3 = game.get_clock().get_timer(player3)


    #check if player1's timer is stopped and if at least 1 second has passed
    assert not clock_player1.is_running()
    assert clock_player1.get_remaining_time() <= 100 * 1000 - 1000 # 100sec - 1sec
    assert clock_player1.get_remaining_time() >= 100 * 1000 - 2000 # >= 100sec - 2sec, so 1sec precision (maybe very slow computer)

    assert clock_player2.is_running()
    assert not clock_player3.is_running()
    assert clock_player3.get_remaining_time() == clock_player3.get_initial_time()

    sleep(1) # simulate a timeout for player2

    assert clock_player2.get_elapsed_time() >= 1000 # 1 sec

    action = Action(ActionType.PASS)
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    ce = response.get_response()
    assert ce.get_exception_code() == ExceptionCode.TIME_OUT
    game = ce.get_data()
    assert isinstance(game, Game)

    clock_player1 = game.get_clock().get_timer(player1)
    clock_player2 = game.get_clock().get_timer(player2)
    clock_player3 = game.get_clock().get_timer(player3)

    assert not clock_player1.is_running()
    assert clock_player1.get_remaining_time() <= 100 * 1000 - 1000
    assert clock_player1.get_remaining_time() >= 100 * 1000 - 2000

    assert not clock_player2.is_running()
    assert clock_player2.get_remaining_time() == 0

    assert clock_player3.is_running()

    sleep(1)

    assert clock_player3.get_elapsed_time() >= 1000 # 1 sec

    action = Action(ActionType.PASS)
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()

    clock_player1 = game.get_clock().get_timer(player1)
    clock_player2 = game.get_clock().get_timer(player2)
    clock_player3 = game.get_clock().get_timer(player3)

    assert clock_player1.is_running()
    assert clock_player1.get_remaining_time() <= 100 * 1000 - 1000
    assert clock_player1.get_remaining_time() >= 100 * 1000 - 2000
    assert not clock_player2.is_running()
    assert clock_player2.get_remaining_time() == 0
    assert not clock_player3.is_running()
    assert clock_player3.get_remaining_time() <= 5 * 1000 - 1000
    assert clock_player3.get_remaining_time() >= 5 * 1000 - 2000

    return






    
def test_undo():
    
    # undo word placement
    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    request = Request(RequestType.START_GAME,
                      StartGame(nb_players=1, dictionary_path=os.path.join(RESOURCES_DIR, "dictionaries", "testCWP.txt")))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    rack_copy = game.get_current_player().get_rack()
    bag_copy = game.get_bag()
    board_copy = game.get_board()
    
    x = 7
    y = 7
    direction = Direction.HORIZONTAL
    word = [game.get_current_player().get_rack().get_letters()[-1]]
    action = Action(ActionType.WORD_PLACEMENT, WordPlacement(word, [0], x, y, direction))
    
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    assert game.get_bag() == bag_copy
    assert game.get_current_player().get_rack() == rack_copy
    assert game.get_board() == board_copy
    
    # undo trade letters
    letters_to_trade = game.get_current_player().get_rack().get_letters()
    bag_copy = game.get_bag()
    rack_copy = game.get_current_player().get_rack()

    action = Action(ActionType.TRADE_LETTERS, TradeLetters(letters_to_trade))
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
        
    assert bag_copy == game.get_bag() 
    assert rack_copy == game.get_current_player().get_rack()

    # undo pass
    assert game.get_current_player().get_nb_skips() == 0
    
    actionPass = Action(ActionType.PASS)
    request = Request(RequestType.ACTION, actionPass)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game.get_current_player().get_nb_skips() == 1
    
    request = Request(RequestType.UNDO,None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game.get_current_player().get_nb_skips() == 0
    
    # undo surrender
    
    request = Request(RequestType.START_GAME, StartGame(nb_players=2))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game.get_current_player().is_surrendered() == False
    
    actionSurrender = Action(ActionType.SURRENDER)
    request = Request(RequestType.ACTION, actionSurrender)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game.get_current_player().is_surrendered() == True
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game.get_current_player().is_surrendered() == False   
    
def test_redo():
    
    # redo word placement
    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    request = Request(RequestType.START_GAME,
                      StartGame(nb_players=1, dictionary_path=os.path.join(RESOURCES_DIR, "dictionaries", "testCWP.txt")))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    word = [game.get_current_player().get_rack().get_letters()[-1]]
    x = 7
    y = 7
    direction = Direction.HORIZONTAL
    action = Action(ActionType.WORD_PLACEMENT, WordPlacement(word, [0], x, y, direction))
    
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    bagWP = game.get_bag()
    rackWP = game.get_current_player().get_rack()
    boardWP = game.get_board()
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    request = Request(RequestType.REDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    assert bagWP == game.get_bag()
    assert rackWP == game.get_current_player().get_rack()
    assert boardWP == game.get_board()
    
    # redo trade letters
    
    initial_rack = game.get_current_player().get_rack()
    letters_to_trade = initial_rack.get_letters()

    action = Action(ActionType.TRADE_LETTERS, TradeLetters(letters_to_trade))
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    bagTL = game.get_bag()
    rackTL = game.get_current_player().get_rack()
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    request = Request(RequestType.REDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    assert bagTL == game.get_bag()
    assert rackTL == game.get_current_player().get_rack()
    
    #redo pass
    actionPass = Action(ActionType.PASS)
    request = Request(RequestType.ACTION, actionPass)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    game_copy = game.get_copy()
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    request = Request(RequestType.REDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game == game_copy
    
    # redo surrender
    request = Request(RequestType.START_GAME, StartGame(nb_players=2))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    actionSurrender = Action(ActionType.SURRENDER)
    request = Request(RequestType.ACTION, actionSurrender)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    game_copy = game.get_copy()
    
    request = Request(RequestType.UNDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    request = Request(RequestType.REDO, None)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    
    assert game == game_copy

def test_request_trade_letters():

    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    request = Request(RequestType.START_GAME,
                      StartGame(nb_players=1, player_names=["Alice"], blitz=True, blitz_time=[100]))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    assert game.get_current_player().get_name() == "Alice"

    # Test trade letters Success
    expected_game = game.get_copy()
    letters_to_trade = expected_game.get_current_player().get_rack().get_letters()
    bag_copy = expected_game.get_bag().get_letters()

    action = Action(ActionType.TRADE_LETTERS, TradeLetters(letters_to_trade))
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()

    assert game.get_current_player().get_rack() != letters_to_trade
    letters_traded = game.get_current_player().get_rack().get_letters()
    for letter in letters_traded:
        bag_copy.remove(letter)

    for letter in letters_to_trade:
        assert letter in game.get_bag().get_letters()
        bag_copy.append(letter)

    assert game.get_bag().get_letters() == bag_copy

    # Test trade letters that are not in the rack

    expected_game = game.get_copy()
    letters_to_trade = [Letter("W", 1), Letter("W", 3), Letter("W", 3), Letter("W", 3), Letter("W", 3)
                        , Letter("W", 3), Letter("W", 3)]

    action = Action(ActionType.TRADE_LETTERS, TradeLetters(letters_to_trade))
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    
def test_request_word_placement():
    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    request = Request(RequestType.START_GAME,
                      StartGame(nb_players=1, dictionary_path=os.path.join(RESOURCES_DIR, "dictionaries", "testCWP.txt")))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    assert game.get_board().is_blank() == True
    
    expected_game = game.get_copy()
    bag_copy = expected_game.get_bag()
    rack_copy = expected_game.get_current_player().get_rack()
    board_copy = expected_game.get_board()
    
    letter_to_place = game.get_current_player().get_rack().get_letters()[-1]
    x = 7
    y = 7
    direction = Direction.HORIZONTAL
    word = [letter_to_place]
    
    action = Action(ActionType.WORD_PLACEMENT, WordPlacement(word, [0], x, y, direction))
    request = Request(RequestType.ACTION, action)
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    assert isinstance(response.get_response(), Game)
    game = response.get_response()
    
    received_letter = game.get_current_player().get_rack().get_letters()[-1]
    
    bag_copy.remove(received_letter)
    rack_copy.add(received_letter)
    rack_copy.remove(letter_to_place)
    board_copy.set_tile(x, y, Tile(letter=letter_to_place, word_multiplier=2))
    
    assert game.get_bag() == bag_copy    
    assert game.get_current_player().get_rack() == rack_copy
    assert game.get_board() == board_copy
    
    