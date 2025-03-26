from http.client import responses
from threading import Thread
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Controller.Controller import Controller
from scrabble.Communication.Request.ChangeName import ChangeName
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Communication.Response.ControllerException import ControllerException

from scrabble.services.Logger import Logger
from scrabble.services.GlobalSettings import GlobalSettings

from scrabble.Communication.Communication import Communication

def test_handle_change_name():
    """Test the handle_change_name."""

    global_settings = GlobalSettings()
    communication = Communication(Logger(global_settings))
    controller = Controller(communication, Logger(global_settings))
    controller_thread = Thread(target=controller.start, daemon=True) # daemon=True means that the thread will stop when the main thread stops
    controller_thread.start()



    request = Request(RequestType.START_GAME, StartGame(nb_players=3, player_names=["Alice", "Bob", "Charlie"]))
    communication.send_request(request)

    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    assert game.get_players()[0].get_name() == "Alice"
    assert game.get_players()[1].get_name() == "Bob"
    assert game.get_players()[2].get_name() == "Charlie"



    # Test successful name change
    request = Request(RequestType.CHANGE_NAME, ChangeName(0, "Zoe"))
    communication.send_request(request)
    response = communication.receive_response()
    assert response.get_type() == ResponseType.GAME
    game = response.get_response()
    assert game.get_players()[0].get_name() == "Zoe"

    # Test name conflict
    request = ChangeName(1, "Charlie")
    communication.send_request(Request(RequestType.CHANGE_NAME, request))
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    assert response.get_response().get_exception_code() == ExceptionCode.NAME_ALREADY_USED

    # Test invalid player id
    request = ChangeName(3, "David")
    communication.send_request(Request(RequestType.CHANGE_NAME, request))
    response = communication.receive_response()
    assert response.get_type() == ResponseType.CONTROLLER_EXCEPTION
    assert isinstance(response.get_response(), ControllerException)
    assert response.get_response().get_exception_code() == ExceptionCode.INVALID_ID

def test_controller():
    pass
