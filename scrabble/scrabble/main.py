from threading import Thread
import multiprocessing
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Controller.Controller import Controller
from scrabble.View.ConsoleView import ConsoleView
from scrabble.Communication.Request.StartGame import StartGame
from scrabble.services.GlobalSettings import GlobalSettings
from scrabble.services.Logger import Logger
from scrabble.services.options_parser import parse_and_get_gs_sg

def main():

    multiprocessing.set_start_method("spawn")

    global_settings, start_game = parse_and_get_gs_sg()

    logger = Logger(global_settings)
    communication = Communication(logger)

    controller = Controller(communication, logger)
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    view = None

    if start_game:
        view = ConsoleView(communication, logger)
        communication.send_request(Request(RequestType.START_GAME, start_game))
    else:
        from scrabble.View.GraphicView import GraphicView
        view = GraphicView(communication, logger)


    view.run()








if __name__ == "__main__":
    main()