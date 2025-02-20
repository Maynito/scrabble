from scrabble.Model.AI.Gaddag import GADDAG
from scrabble.Model.Dictionary import Dictionary

from time import time

def _performance_test():
    dictionary = Dictionary()
    dico_words = dictionary.get_dict()
    gaddag = GADDAG()

    short_dict = list(dico_words)[:10000]

    for word in short_dict:
        gaddag.add_word(word)

    assert "autarchy" in short_dict
    assert gaddag.check_word("autarchy")

    start = time()
    for i in range(10000):
        assert gaddag.check_word("autarchy")
    end = time()
    gaddag_time = end - start

    start = time()
    for i in range(10000):
        for word in short_dict:
            if word == "autarchy":
                break
    end = time()
    dummy_time = end - start

    start = time()
    for i in range(10000):
        assert "autarchy" in short_dict
    end = time()
    dict_time = end - start

    assert gaddag_time < dict_time
    assert gaddag_time < dummy_time

def test_gaddag():
    gaddag = GADDAG()
    dictionary = {"WORLD", "WORDS", "WOOD", "COLD", "WORLDS", "HELLO", "HOW", "LOW"}

    for word in dictionary:
        gaddag.add_word(word)

    # Test add_word and check_word
    assert gaddag.check_word("HELLO") == True
    assert gaddag.check_word("AZE") == False

    # Test contains_prefix
    prefixes = gaddag.contains_prefix("WO")
    assert "WORDS" in prefixes
    assert "WOOD" in prefixes
    assert "WORLD" in prefixes
    assert "WORLDS" in prefixes

    assert "HELLO" not in prefixes
    assert "HOW" not in prefixes
    assert "LOW" not in prefixes

    # Test contains_suffix
    suffixes = gaddag.contains_suffix("LD")
    assert "WORLD" in suffixes
    assert "COLD" in suffixes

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
    assert "WORLDS" in infixes



    # Test performance
    #_performance_test()
