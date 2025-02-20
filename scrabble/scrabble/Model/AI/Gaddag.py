from scrabble.Model.AI.Node import Node

class GADDAG:
    """This class represents a Generalized Additive Directed Acyclic Graph (GADDAG) used for word search.

    :param root: The root node of the GADDAG.
    :type root: Node
    """

    def __init__(self):
        """Constructor method."""
        self.root = Node()

    def add_word(self, word: str) -> None:
        """Adds a word to the GADDAG.

        :param word: The word to add
        :type word: str
        :return: None
        """
        word = word.upper()
        for i in range(len(word)):
            left_part = word[:i]
            right_part = word[i:]
            reversed_left_part = left_part[::-1]

            augmented_word = reversed_left_part + '+' + right_part
            self._insert(augmented_word)

    def _insert(self, augmented_word: str) -> None:
        """Inserts an augmented word into the GADDAG.

        :param augmented_word: The augmented word to insert
        :type augmented_word: str
        :return: None
        """
        current_node = self.root
        for char in augmented_word:
            current_node = current_node.add_child(char)
        current_node.is_end_of_word = True

