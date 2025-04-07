class Node:
    """This class represents a node in the word search tree (GADDAG).

    :param _children: A dictionary of children nodes, where the key is the character representing the edge to the child.
    :type _children: dict
    :param _is_end_of_word: A boolean indicating whether the node represents the end of a word.
    :type _is_end_of_word: bool
    """

    def __init__(self):
        """Constructor method."""
        self._children = {}
        self._is_end_of_word = False

    def add_child(self, char: str) -> 'Node':
        """Adds a child to the node.

        :param char: The character representing the child to add.
        :type char: str
        :return: The added or existing child node.
        :rtype: Node
        """
        if char not in self._children:
            self._children[char] = Node()
        return self._children[char]

    def get_child(self, char: str) -> 'Node | None':
        """Retrieves a child from the node.

        :param char: The character representing the child to retrieve.
        :type char: str
        :return: The child node corresponding to the character, or None if it does not exist.
        :rtype: Node
        """
        return self._children[char]

    def get_children(self) -> dict:
        """This method returns the children of the node.

        :return: The children of the node
        :rtype: dict
        """
        return self._children

    def is_end_of_word(self) -> bool:
        """This method returns True if the node is the end of a word, False otherwise.

        :return: True if the node is the end of a word, False otherwise
        :rtype: bool
        """
        return self._is_end_of_word

    def set_is_end_of_word(self, val: bool) -> None:
        """This method sets the node as the end of a word.

        :return: None
        """
        self._is_end_of_word = val
