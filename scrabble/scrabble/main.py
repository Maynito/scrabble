import multiprocessing
import sys
from threading import Thread

from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Communication.Response.ExceptionCode import ExceptionCode
from scrabble.Communication.Response.Response import Response
from scrabble.Communication.Response.ResponseType import ResponseType
from scrabble.Controller.Controller import Controller
from scrabble.View.ConsoleView import ConsoleView
from scrabble.Communication.Request.Contest import Contest
from scrabble.services.Logger import Logger
from scrabble.services.options_parser import parse_args_to_get_gs_sg_ct


def contest_execution(communication : Communication, logger : Logger, contest : Contest):

    request = Request(RequestType.CONTEST, contest)
    communication.send_request(request)
    response = communication.receive_response()

    if response.get_type() == ResponseType.CONTROLLER_SUCCESS:
        logger.verbose("Contest finished successfully")
        cs = response.get_response()
        action = cs.get_data()
        print("The best action according to the AI is :")
        print(action)
    elif response.get_type() == ResponseType.CONTROLLER_EXCEPTION:
        logger.verbose("Contest failed")
        ce = response.get_response()
        exception_code = ce.get_exception_code()
        if exception_code == ExceptionCode.CONTEST_GAME_INVALID:
            print("The game is invalid", file=sys.stderr)
        if exception_code == ExceptionCode.CONTEST_AI_INVALID:
            print("The AI is invalid", file=sys.stderr)

    return




def main():
    multiprocessing.set_start_method("spawn")

    global_settings, start_game, contest = parse_args_to_get_gs_sg_ct()

    logger = Logger(global_settings)
    communication = Communication(logger)

    controller = Controller(communication, logger)
    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    view = None

    if contest:
        contest_execution(communication, logger, contest)
        return

    if start_game:
        view = ConsoleView(communication, logger)
        communication.send_request(Request(RequestType.START_GAME, start_game))
    else:
        from scrabble.View.GraphicView import GraphicView
        view = GraphicView(communication, logger)

    view.run()


if __name__ == "__main__":
    main()
