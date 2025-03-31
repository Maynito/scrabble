import os

class Dictionary: 
    """This class represents the dictionary.

    :param path : the path to the dictionary file
    :type path : str
    :param lang : the language of the dictionary
    :type : str
    
    """

    def __init__(self, path : str = None, lang : str = "en"):
        """Constructor method"""

        assert path is None or isinstance(path, str), "path must be a str"
        assert isinstance(lang, str), "lang must be a str"
        
        if path is None:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            project_dir = os.path.dirname(script_dir)
            path = os.path.join(project_dir, "resources/dictionaries", lang + ".txt")
        else:
            lang = "custom"
            
        self._path = path
        self._dict = {}
        self._lang = lang
        

        reader = open(self._path, "r")
        for line in reader:
            self._dict[line.strip().upper()] = True
        reader.close()

    def get_lang(self) -> str:
        """This method returns the language of the dictionary.
        
        :return: The language of the dictionary
        :rtype: str
        """
        return self._lang

    def is_custom(self) -> bool:
        """This method returns True if the dictionary is a custom dictionary.

        :return: True if the dictionary is a custom dictionary, False otherwise
        :rtype: bool
        """
        return self._lang == "custom"
        
    def is_word_in(self, word : str) -> bool:
        """This method checks if a word is in the dictionary.
        
        :param word: the word we want to checks
        :type word: str 
        :return: True if the word exist in the dictionary, False otherwise
        :rtype: bool
        """
        assert isinstance(word, str), "word must be a str"
        return word.upper() in self._dict
    
    def get_path(self) -> str:
        """This method returns the path of the dictionary.
        
        :return: The path of the dictionary
        :rtype: str
        """
        return self._path

    def get_dict(self):
        """This method return the dictionary of the class

        :return: The dictionary
        :rtype: dict
        """
        return self._dict
    
    def __str__(self):
        return "Dictionary(" + str(self._dict) + ")"
    
    def __eq__(self, other):
        if isinstance(other, Dictionary):
            if len(self._dict) != len(other.get_dict()):
                return False
            
            for word in self._dict:
                if not word in other.get_dict():
                    return False
                
            return True
        
        return False
    
    def __ne__ (self, other):
        return not self.__eq__(other)