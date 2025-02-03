from scrabble.utils import printDebug, printVerbose

class Dictionary: 
    """This class represents the dictionary.

    :param : 
    :type : 
    
    """

    def __init__(self):
        """Constructor method"""

        printDebug("Dictionary created: " + str(self))
        
    def is_word_in(self, word : str):
        """This method checks if a word is in the dictionary.
        
        :param word: the word we want to checks
        :type word: str 
        :return: True if the word exist in the dictionary, False otherwise
        :rtype: bool
        """
        
        return False

    #todo __eq__ and __ne__ methods