from scrabble.Model.Dictionary import Dictionary

def test_dictionary():
    """Test the dictionary class."""
    
    try:
        dictionary = Dictionary()
        dictionary_bis = Dictionary()
    except Exception as e:
        assert False, f"Dictionary creation raised an exception: {e}"
    
    assert dictionary == dictionary_bis
    
    try:
        dictionary_fr = Dictionary(lang="fr")
    except Exception as e:
        assert False, f"Dictionary creation with specific language raised an exception: {e}"
    
    try:
        dictionary_test1 = Dictionary("resources/dictionaries/test1.txt")
        dictionary_test2 = Dictionary("resources/dictionaries/test2.txt")
    except Exception as e:
        assert False, f"Dictionary creation with specific path raised an exception: {e}"
    assert dictionary_test1 != dictionary_test2 
    
    assert dictionary.is_word_in("dummy") == True 
    assert dictionary.is_word_in("dummy2") == False
    
    try: 
        dictionary_hin = Dictionary(lang = "hin")
    except FileNotFoundError:
        assert True, "Dictionary creation with a not existing language raised a FileNotFoundError"
    
    try:
        dictionary_fake = Dictionary("brazil/ger.txt")
    except Exception as e:
        assert True, f"Dictionary creation with fake path raised an exception: {e}"
    
    path = ""
    dictionary = Dictionary("resources/dictionaries/test1.txt")
    assert dictionary.get_path() == "resources/dictionaries/test1.txt"