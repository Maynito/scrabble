from threading import Thread
from options_parser import optionsParser, getOption
from scrabble.Communication.Communication import Communication
from scrabble.Communication.Request.Request import Request
from scrabble.Communication.Request.RequestType import RequestType
from scrabble.Controller.Controller import Controller
from scrabble.View.ConsoleView import ConsoleView
from scrabble.Communication.Request.StartGame import options_to_StartGame

def main():
    options = optionsParser()
    communication = Communication()
    controller = Controller(communication)
    view = None
    if not getOption("gui"):
        view = ConsoleView(communication)

    controller_thread = Thread(target=controller.start, daemon=True)
    controller_thread.start()

    if not getOption("gui"):
        communication.send_request(Request(RequestType.START_GAME, options_to_StartGame(options)))

    view.run()








if __name__ == "__main__":
    main()