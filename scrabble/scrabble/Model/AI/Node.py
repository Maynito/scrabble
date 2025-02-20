class Node:
    """This class represents a node in the word search tree (GADDAG).

    :param children: A dictionary of children nodes, where the key is the character representing the edge to the child.
    :type children: dict
    :param is_end_of_word: A boolean indicating whether the node represents the end of a word.
    :type is_end_of_word: bool
    """

    def __init__(self):
        """Constructor method."""
        self.children = {}
        self.is_end_of_word = False

    def add_child(self, char: str) -> 'Node':
        """Adds a child to the node.

        :param char: The character representing the child to add.
        :type char: str
        :return: The added or existing child node.
        :rtype: Node
        """
        if char not in self.children:
            self.children[char] = Node()
        return self.children[char]

    def get_child(self, char: str) -> 'Node | None':
        """Retrieves a child from the node.

        :param char: The character representing the child to retrieve.
        :type char: str
        :return: The child node corresponding to the character, or None if it does not exist.
        :rtype: Node
        """
        return self.children.get(char, None)
