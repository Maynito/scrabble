import pytest
from scrabble.Model.Dictionary import Dictionary

def test_dictionary():
    """Test the dictionary class."""
    
    dictionary = Dictionary()
    dictionary_bis = Dictionary()
    
    assert dictionary == dictionary_bis
    
    dictionary_fr = Dictionary(lang="fr")
    
    dictionary_test1 = Dictionary("resources/dictionaries/test1.txt")
    dictionary_test2 = Dictionary("resources/dictionaries/test2.txt")
    assert dictionary_test1 != dictionary_test2 
    
    assert dictionary.is_word_in("dummy") == True 
    assert dictionary.is_word_in("dummy2") == False
    
    with pytest.raises(Exception):
        dictionary_hin = Dictionary(lang = "hin")
    
    with pytest.raises(Exception):
        dictionary_fake = Dictionary("brazil/ger.txt")
    
    
    path = ""
    dictionary = Dictionary("resources/dictionaries/test1.txt")
    assert dictionary.get_path() == "resources/dictionaries/test1.txt"