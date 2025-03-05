from scrabble.Model.Board import Board
from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter
from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.BagOfLetters import BagOfLetters
from scrabble.Model.Dictionary import Dictionary
from scrabble.Model.Game import Game


def test_board():
    """Test the board class."""
    board = Board(2, 2)
    board_bis = Board(2, 2)
    assert board == board_bis

    letter = Letter("A", 1)
    tile = Tile(letter, 1, 1)
    board2 = Board(2, 2)
    board2.set_tile(1, 1, tile)
    assert board != board2

    board.set_tile(1, 1, tile)
    assert board == board2

    # Test get_width and get_height
    assert board.get_width() == 2
    assert board.get_height() == 2

    # Test get_tile (should return the tile at (1,1))
    assert board.get_tile(1, 1) == tile
    assert board.get_tile(0, 0) is None

    # Test fill_tile
    letter_b = Letter("B", 3)
    tile_b = Tile(None, 0, 0)
    board.set_tile(0, 0, tile_b)
    board.fill_tile(0, 0, letter_b)
    assert board.get_tile(0, 0).get_letter() == letter_b

    # Test is_blank
    board3 = Board(2, 2)
    board3.set_tile(0, 0, Tile(None, 0, 0))
    board3.set_tile(1, 0, Tile(None, 1, 0))
    board3.set_tile(0, 1, Tile(None, 0, 1))
    board3.set_tile(1, 1, Tile(None, 1, 1))
    assert board3.is_blank() == True

    board3.fill_tile(0, 0, Letter("C", 2))
    assert board3.is_blank() == False

    # Test __str__ (basic check)
    assert "Board(2, 2" in str(board)

    # Test __ne__
    assert board != board3


def test_game():
    """Test the Game class."""
    board = Board(2, 2)
    letter = Letter("A", 1)
    player = Player(0, "player", Rack([]), 0)
    player2 = Player(1, "player2", Rack([]), 0)
    player3 = Player(2, "player3", Rack([]), 0)
    bag = BagOfLetters([letter])
    dictionary = Dictionary()

    game = Game(board, [player, player2], bag, dictionary)
    game2 = game.get_copy()
    assert game == game2
    
    assert game.get_nb_players() == 2
    game2 = Game(board, [player, player2, player3], bag, dictionary)
    assert game2.get_nb_players() == 3

    game3 = game.get_copy()
    game3.get_board().set_tile(1, 1, Tile(letter, 1, 2))
    assert game != game3
    game.get_board().set_tile(1, 1, Tile(letter, 1, 2))
    assert game == game3

    game3.get_players()[0].get_rack().add(letter)
    assert game != game3
    game.get_players()[0].get_rack().add(letter)
    assert game == game3

    # Test get_board, get_players, get_bag, get_dictionary
    assert game.get_board() == board
    assert game.get_players() == [player, player2]
    assert game.get_bag() == bag
    assert game.get_dictionary() == dictionary

    # Test get_current_player and set_current_player
    assert game.get_current_player() == player
    game.set_current_player(player2)
    assert game.get_current_player() == player2

    # Test get_player_by_id
    assert game.get_player_by_id(0) == player
    assert game.get_player_by_id(1) == player2

    try:
        game.get_player_by_id(2)
        assert False
    except AssertionError:
        pass

    # Test set_current_player_by_id
    game.set_current_player_by_id(0)
    assert game.get_current_player() == player

    # Test __str__ (basic check)
    assert str(game) == "Game(\n" \
                        "  board=\n" \
                        + str(board) + "\n" \
                        "  current_player=\n" \
                        + str(player) + "\n" \
                        "  players=\n" \
                        + str(player) + "\n" \
                        + str(player2) + "\n" \
                        "  bag=\n" \
                        + str(bag) + "\n" \
                        ")"

    assert game != "not a game"
