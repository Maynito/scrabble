import gaddag

from scrabble.Model.AI.Gaddag import GADDAG
from scrabble.Model.Dictionary import Dictionary

from time import time


def _performance_test():
    dictionary = Dictionary(None, "fr")
    dico_words = dictionary.get_dict()

    gdg = gaddag.GADDAG(dico_words)

    assert dictionary.is_word_in("zythums")
    assert "zythums" in gdg

    start = time()
    for i in range(1000000):
        assert "zythums" in gdg
    end = time()
    gaddag_time = end - start

    start = time()
    for i in range(1000000):
        assert dictionary.is_word_in("zythums")
    end = time()
    dict_time = end - start


def test_gaddag():
    my_gaddag = GADDAG()
    dictionary = {"WORLD", "WORDS", "WOOD",
                  "COLD", "WORLDS", "HELLO", "HOW", "LOW"}

    fast_gaddag = gaddag.GADDAG(dictionary)

    for word in dictionary:
        my_gaddag.add_word(word)

    # Test add_word and check_word
    assert my_gaddag.check_word("hello")
    assert my_gaddag.check_word("aze") == False

    assert "hello" in fast_gaddag
    assert "aze" not in fast_gaddag

    # Test contains_prefix
    prefixes = my_gaddag.contains_prefix("wo")
    assert "words" in prefixes
    assert "wood" in prefixes
    assert "world" in prefixes
    assert "worlds" in prefixes

    assert "hello" not in prefixes
    assert "how" not in prefixes
    assert "low" not in prefixes

    fast_gaddag_prefixes = fast_gaddag.starts_with("wo")
    assert "words" in fast_gaddag_prefixes
    assert "wood" in fast_gaddag_prefixes
    assert "world" in fast_gaddag_prefixes
    assert "worlds" in fast_gaddag_prefixes

    assert "hello" not in fast_gaddag_prefixes
    assert "how" not in fast_gaddag_prefixes

    # Test contains_suffix
    suffixes = my_gaddag.contains_suffix("ld")
    assert "world" in suffixes
    assert "cold" in suffixes

    assert "hello" not in suffixes
    assert "how" not in suffixes
    assert "low" not in suffixes

    fast_gaddag_suffixes = fast_gaddag.ends_with("ld")
    assert "world" in fast_gaddag_suffixes
    assert "cold" in fast_gaddag_suffixes

    assert "hello" not in fast_gaddag_suffixes
    assert "how" not in fast_gaddag_suffixes
    assert "low" not in fast_gaddag_suffixes

    # Test contains_infix
    infixes = my_gaddag.contains_infix("or")
    assert "world" in infixes
    assert "words" in infixes

    assert "hello" not in infixes
    assert "how" not in infixes
    assert "low" not in infixes

    fast_gaddag_infixes = fast_gaddag.contains("or")
    assert "world" in fast_gaddag_infixes
    assert "words" in fast_gaddag_infixes

    assert "hello" not in fast_gaddag_infixes
    assert "how" not in fast_gaddag_infixes
    assert "low" not in fast_gaddag_infixes

    # Test performance
    # _performance_test()
