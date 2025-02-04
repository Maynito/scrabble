from scrabble.Model.Dictionary import Dictionary

def test_dictionary():
    """Test the dictionary class."""
    dictionary = Dictionary()
    dictionary_bis = Dictionary()
    assert dictionary == dictionary_bis
    
    dictionary_test1 = Dictionary("ressources/dictionaries/test1.txt")
    dictionary_test2 = Dictionary("ressources/dictionaries/test2.txt")
    assert dictionary_test1 != dictionary_test2 
    
    assert dictionary.is_word_in("dummy") == True 
    assert dictionary.is_word_in("dummy2") == False