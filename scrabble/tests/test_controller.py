from threading import Thread
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Controller.Controller import Controller
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Response.ControllerException import ControllerException
from scrabble.Model.Game import Game

from scrabble.services.Logger import Logger
from scrabble.services.GlobalSettings import GlobalSettings

from scrabble.Communication.Communication import Communication




def test_request_change_name():

    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()


    request = Request(RequestType.START_GAME, StartGame(nb_players=3, player_names=["Alice", "Bob", "Charlie"], blitz=True))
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

