from scrabble.Model.AI.Node import Node
from scrabble.Model.AI.Gaddag import GADDAG

def test_gaddag():
    gaddag = GADDAG()
    words = ["HELLO", "WORLD", "WORDS", "WOOD", "HOW", "LOW"]
    for word in words:
        gaddag.add_word(word)

    # Test add_word and check_word
    assert gaddag.check_word("HELLO") == True
    assert gaddag.check_word("TEST") == False

    # Test contains_prefix
    prefixes = gaddag.contains_prefix("WO")
    assert "WORDS" in prefixes
    assert "WOOD" in prefixes
    assert "WORLD" in prefixes

    assert "HELLO" not in prefixes
    assert "HOW" not in prefixes
    assert "LOW" not in prefixes
    assert "WORLDS" not in prefixes

    # Test contains_suffix
    suffixes = gaddag.contains_suffix("LD")
    assert "WORLD" in suffixes

    assert "COLD" not in suffixes
    assert "HELLO" not in suffixes
    assert "HOW" not in suffixes
    assert "LOW" not in suffixes

    # Test contains_infix
    infixes = gaddag.contains_infix("OR")
    assert "WORLD" in infixes
    assert "WORDS" in infixes

    assert "HELLO" not in infixes
    assert "HOW" not in infixes
    assert "LOW" not in infixes
    assert "WORLDS" not in infixes
