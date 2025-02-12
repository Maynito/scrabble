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
    SCRRABLE2_PATH = os.path.join(SCRABBLE_PATH, "scrabble")
    RESOURCES_PATH = os.path.join(SCRRABLE2_PATH, "resources")
    DICT_PATH = os.path.join(RESOURCES_PATH, "dictionaries")

    dictionary_test1 = Dictionary(os.path.join(DICT_PATH, "test1.txt"))
    dictionary_test2 = Dictionary(os.path.join(DICT_PATH, "test2.txt"))
    assert dictionary_test1 != dictionary_test2 
    
    assert dictionary.is_word_in("dummy") == True 
    assert dictionary.is_word_in("dummy2") == False
    
    with pytest.raises(Exception):
        dictionary_hin = Dictionary(lang = "hin")

    with pytest.raises(Exception):
        dictionary_fake = Dictionary("brazil/ger.txt")
    

    assert dictionary_test1.get_path() == os.path.join(DICT_PATH, "test1.txt")