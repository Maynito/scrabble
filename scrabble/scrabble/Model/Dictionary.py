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
            project_dir = os.path.dirname(os.path.dirname(script_dir))
            path = os.path.join(project_dir, "resources/dictionaries", lang + ".txt")
            
        self.path = path
        self.dict = {}
        
        try:
            reader = open(self.path, "r")
            for line in reader:
                self.dict[line.strip()] = True
            reader.close()
        except FileNotFoundError:
            raise FileNotFoundError(f"No such file or directory: '{self.path}'")

        
    def is_word_in(self, word : str) -> bool:
        """This method checks if a word is in the dictionary.
        
        :param word: the word we want to checks
        :type word: str 
        :return: True if the word exist in the dictionary, False otherwise
        :rtype: bool
        """
        assert isinstance(word, str), "word must be a str"
        return word in self.dict
    
    def get_path(self) -> str:
        """This method returns the path of the dictionary.
        
        :return: The path of the dictionary
        :rtype: str
        """
        return self.path
    
    def __str__(self):
        return "Dictionary(" + str(self.dict) + ")"
    
    def __eq__(self, other):
        if isinstance(other, Dictionary):
            if len(self.dict) != len(other.dict):
                return False
            
            for word in self.dict:
                if not word in other.dict:
                    return False
                
            return True
        
        return False
    
    def __ne__ (self, other):
        return not self.__eq__(other)