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

    def check_word(self, word: str) -> bool:
        """Checks if a word is in the GADDAG.

        :param word: The word to check
        :type word: str
        :return: bool
        """
        word = word.upper()
        for i in range(len(word)):
            left_part = word[:i]
            right_part = word[i:]
            reversed_left_part = left_part[::-1]

            augmented_word = reversed_left_part + '+' + right_part
            if not self._search(augmented_word):
                return False
        return True

    def _search(self, augmented_word: str) -> bool:
        """Searches for an augmented word in the GADDAG.

        :param augmented_word: The augmented word to search
        :type augmented_word: str
        :return: bool
        """
        current_node = self.root
        for char in augmented_word:
            if char not in current_node.children:
                return False
            current_node = current_node.children[char]
        return current_node.is_end_of_word

    def contains_prefix(self, prefix: str) -> list[str]:
        """Returns a list of words that contain a given prefix.

        :param prefix: The prefix to search for
        :type prefix: str
        :return: list[str]
        """
        prefix = prefix.upper()
        for i in range(len(prefix)):
            left_part = prefix[:i]
            right_part = prefix[i:]
            reversed_left_part = left_part[::-1]

            augmented_prefix = reversed_left_part + '+' + right_part
            return self._search_prefix(augmented_prefix)

    def _search_prefix(self, augmented_prefix: str) -> list[str]:
        """Searches for words that contain a given prefix.

        :param augmented_prefix: The augmented prefix to search for
        :type augmented_prefix: str
        :return: list[str]
        """
        current_node = self.root
        for char in augmented_prefix:
            if char not in current_node.children:
                return []
            current_node = current_node.children[char]
        return self._collect_words(current_node, augmented_prefix)

    def contains_suffix(self, suffix: str) -> list[str]:
        """Returns a list of words that contain a given suffix.

        :param suffix: The suffix to search for
        :type suffix: str
        :return: list[str]
        """
        suffix = suffix.upper()
        for i in range(len(suffix)):
            left_part = suffix[:i]
            right_part = suffix[i:]
            reversed_left_part = left_part[::-1]

            augmented_suffix = reversed_left_part + '+' + right_part
            return self._search_suffix(augmented_suffix)

    def _search_suffix(self, augmented_suffix: str) -> list[str]:
        """Searches for words that contain a given suffix.

        :param augmented_suffix: The augmented suffix to search for
        :type augmented_suffix: str
        :return: list[str]
        """
        current_node = self.root
        for char in augmented_suffix:
            if char not in current_node.children:
                return []
            current_node = current_node.children[char]
        return self._collect_words(current_node, augmented_suffix)

    def contains_infix(self, infix: str) -> list[str]:
        """Returns a list of words that contain a given infix.

        :param infix: The infix to search for
        :type infix: str
        :return: list[str]
        """
        infix = infix.upper()
        for i in range(len(infix)):
            left_part = infix[:i]
            right_part = infix[i:]
            reversed_left_part = left_part[::-1]

            augmented_infix = reversed_left_part + '+' + right_part
            return self._search_infix(augmented_infix)

    def _search_infix(self, augmented_infix: str) -> list[str]:
        """Searches for words that contain a given infix.

        :param augmented_infix: The augmented infix to search for
        :type augmented_infix: str
        :return: list[str]
        """
        current_node = self.root
        for char in augmented_infix:
            if char not in current_node.children:
                return []
            current_node = current_node.children[char]
        return self._collect_words(current_node, augmented_infix)

    def _collect_words(self, node: Node, prefix: str) -> list[str]:
        """Collects words that contain a given prefix.

        :param node: The node to start collecting from
        :type node: Node
        :param prefix: The prefix to search for
        :type prefix: str
        :return: list[str]
        """
        words = []
        if node.is_end_of_word:
            words.append(prefix)
        for child in node.children:
            words += self._collect_words(node.children[child], prefix + child)
        return words
