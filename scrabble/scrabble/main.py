
from options_parser import optionsParser
from i18n import _

def main():
    optionsParser()
    print(_("Welcome to the Scrabble game!"))



if __name__ == "__main__":
    main()