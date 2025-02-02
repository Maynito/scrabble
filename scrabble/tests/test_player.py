from scrabble.Model.Player import Player

from scrabble.Model.Rack import Rack


def test_player():
    """Test the player class."""

    rack = Rack([])

    player = Player(0, "player", rack, 0)
    assert player.get_id() == 0
    assert player.get_name() == "player"
    assert player.get_rack() == rack
    assert player.get_score() == 0
    assert player.get_surrendered() == False
    assert str(player) == "Player(0, player, Rack([]), 0, False)"

    player.set_name("new_name")
    player.set_score(10)
    player.set_surrendered(True)

    assert player.get_id() == 0
    assert player.get_name() == "new_name"
    assert player.get_rack() == rack
    assert player.get_score() == 10
    assert player.get_surrendered() == True
    assert str(player) == "Player(0, new_name, Rack([]), 10, True)"

    player.add_score(5)

    assert player.get_id() == 0
    assert player.get_name() == "new_name"
    assert player.get_rack() == rack
    assert player.get_score() == 15
    assert player.get_surrendered() == True
    assert str(player) == "Player(0, new_name, Rack([]), 15, True)"
