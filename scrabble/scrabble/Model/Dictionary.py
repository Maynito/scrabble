from scrabble.utils import printDebug, printVerbose
from scrabble.options_parser import getOption, optionsParser

class Dictionary: 
    """This class represents the dictionary.

    :param path : the path to the dictionary file
    :type path : str
    :param : 
    :type : 
    
    """

    def __init__(self,path : str = None):
        """Constructor method"""
        
        if path == None :
            optionsParser()
            filename = getOption("filename")
            if filename != None:
                path = filename
            else: 
                lang = getOption("language")
                path = "ressources/dictionaries/" + lang + ".txt"
            
        self.path = path
        self.dict = {}
        
        try:
            reader = open(self.path, "r")
            for line in reader:
                self.dict[line.strip()] = True
            reader.close()
        except FileNotFoundError:
            printDebug("Dictionary could not be create: " + str(self))
            raise FileNotFoundError(f"No such file or directory: '{self.path}'")
        
        printDebug("Dictionary created: " + str(self))
        
    def is_word_in(self, word : str):
        """This method checks if a word is in the dictionary.
        
        :param word: the word we want to checks
        :type word: str 
        :return: True if the word exist in the dictionary, False otherwise
        :rtype: bool
        """
        return word in self.dict
    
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