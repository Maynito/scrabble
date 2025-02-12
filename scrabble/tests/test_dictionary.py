import pytest
import os
from scrabble.Model.Dictionary import Dictionary

def test_dictionary():
    """Test the dictionary class."""
    
    dictionary = Dictionary()
    dictionary_bis = Dictionary()
    
    assert dictionary == dictionary_bis
    
    dictionary_fr = Dictionary(lang="fr")

    SCRIPT_PATH = os.path.dirname(os.path.realpath(__file__))
    SCRABBLE_PATH = os.path.dirname(SCRIPT_PATH)
    TEST_PATH = os.path.join(SCRABBLE_PATH, "tests")
    RESOURCES_PATH = os.path.join(TEST_PATH, "resources")
    DICT_PATH = os.path.join(RESOURCES_PATH, "dictionaries")
    
    with pytest.raises(Exception):
        dictionary_path_not_str = Dictionary(path=1)
        
    with pytest.raises(Exception):
        dictionary_lang_not_str = Dictionary(lang=1)

    dictionary_test1 = Dictionary(os.path.join(DICT_PATH, "test1.txt"))
    dictionary_test2 = Dictionary(os.path.join(DICT_PATH, "test2.txt"))
    assert dictionary_test1 != dictionary_test2 
    assert dictionary_test1.is_word_in("dummy") == dictionary_test2.is_word_in("dummy")
    
    assert dictionary_test1.is_word_in("dummy") == True
    assert dictionary_test1.is_word_in("sausage") == True
    assert dictionary_test1.is_word_in("gamble") == True
    assert dictionary_test1.is_word_in("franck") == True
    
    assert dictionary_test1.is_word_in("gumble") == False
    
    with pytest.raises(Exception):
        dictionary_hin = Dictionary(lang="hin")
        
    with pytest.raises(Exception):
        dictionary_fake = Dictionary(path="brazil/ger.txt")
    
    assert dictionary_test1.get_path() == os.path.join(DICT_PATH, "test1.txt")
    assert dictionary_test2.get_path() != os.path.join(DICT_PATH, "test1.txt")