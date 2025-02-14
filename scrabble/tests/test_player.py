from scrabble.Model.Player import Player

from scrabble.Model.Rack import Rack


def test_player():
    """Test the player class."""

    rack = Rack([])

    player = Player(0, "player", rack, 0, 0)
    player2 = Player(0, "player", rack, 0, 0)
    assert player.get_id() == 0
    assert player.get_name() == "player"
    assert player.get_rack() == rack
    assert player.get_score() == 0
    assert player.get_surrendered() == False
    assert player.get_nb_skips() == 0
    assert str(player) == "Player(0, player, Rack([]), 0, False)"

    assert player == player2

    player.set_name("new_name")
    player.set_score(10)
    player.set_surrendered(True)
    player.set_nb_skips(1)

    assert player.get_id() == 0
    assert player.get_name() == "new_name"
    assert player.get_rack() == rack
    assert player.get_score() == 10
    assert player.get_surrendered() == True
    assert player.get_nb_skips() == 1
    assert str(player) == "Player(0, new_name, Rack([]), 10, True)"

    assert player != player2

    player.add_score(5)
    player.add_nb_skips()

    assert player.get_id() == 0
    assert player.get_name() == "new_name"
    assert player.get_rack() == rack
    assert player.get_score() == 15
    assert player.get_surrendered() == True
    assert player.get_nb_skips() == 2
    assert str(player) == "Player(0, new_name, Rack([]), 15, True)"

    assert player != player2
