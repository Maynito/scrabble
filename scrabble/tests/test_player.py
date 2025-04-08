from scrabble.Model.Player import Player
from scrabble.Model.Rack import Rack
from scrabble.Model.Letter import Letter


def test_player():
    """Test the Player class with full coverage."""

    rack = Rack([])
    rack2 = Rack([])
    player = Player(0, "player", rack, 0, 0)
    player_but_id_1 = Player(1, "player", rack, 0, 0)
    player2 = Player(0, "player", rack2, 0, 0)

    assert player != player_but_id_1

    assert player.get_id() == 0
    assert player.get_name() == "player"
    assert player.get_rack() == player2.get_rack()
    assert player.get_score() == 0
    assert player.is_surrendered() == False
    assert player.get_nb_skips() == 0
    assert str(player) == "Player(0, player, Rack([]), 0, 0, False, -1)"
    assert player == player2

    player.set_name("new_name")
    assert player != player2
    player.set_name("player")
    assert player == player2

    player.get_rack().add(Letter("A", 1))
    assert player.get_rack() != player2.get_rack()
    player2.get_rack().add(Letter("A", 1))
    assert player.get_rack() == player2.get_rack()
    player.get_rack().remove(Letter("A", 1))
    assert player.get_rack() != player2.get_rack()
    player2.get_rack().remove(Letter("A", 1))
    assert player == player2

    player.set_score(10)
    assert player != player2
    player.set_score(0)
    assert player == player2

    player.set_surrendered(True)
    assert player != player2
    player.set_surrendered(False)
    assert player == player2

    player.set_nb_skips(1)
    assert player != player2
    player.set_nb_skips(0)
    assert player == player2

    player.set_name("new_name")
    player.set_score(10)
    player.set_surrendered(True)
    player.set_nb_skips(1)
    player.get_rack().add(Letter("A", 1))
    assert player.get_name() == "new_name"
    assert player.get_score() == 10
    assert player.is_surrendered() == True
    assert player.get_nb_skips() == 1
    assert str(
        player) == "Player(0, new_name, Rack([Letter(A, 1, False)]), 10, 1, True, -1)"
    assert player != player2

    player.add_score(5)
    player.add_nb_skips()

    assert player.get_score() == 15
    assert player.get_nb_skips() == 2
    assert str(
        player) == "Player(0, new_name, Rack([Letter(A, 1, False)]), 15, 2, True, -1)"
    assert player != player2

    player.reduce_nb_skips()
    assert player.get_nb_skips() == 1
    player.add_nb_skips()

    player3 = Player(1, "other_player", rack, 20, 0)
    assert player != player3

    player4 = Player(0, "new_name", rack, 15, 2)
    player4.set_surrendered(True)
    assert player == player4

    # AssertionError
    not_a_player = "not a player"
    assert player != not_a_player
