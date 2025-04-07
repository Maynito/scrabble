from scrabble.Model.AI.Node import Node


class GADDAG:
    """
    This class represents a Generalized Additive Directed Acyclic Graph (GADDAG) used for word search.

    :param root: The root node of the GADDAG.
    :type root: Node
    """

    def __init__(self):
        """
        Constructor method.
        """
        self.root = Node()

    def add_word(self, word: str) -> None:
        """
        Adds a word to the GADDAG.

        :param word: The word to add
        :type word: str
        :return: None
        """
        word = word.lower()
        for i in range(len(word)):
            left_part = word[:i][::-1]
            right_part = word[i:]
            augmented_word = left_part + '+' + right_part
            self._insert(augmented_word)

    def _insert(self, augmented_word: str) -> None:
        """
        Inserts an augmented word into the GADDAG.

        :param augmented_word: The augmented word to insert
        :type augmented_word: str
        :return: None
        """
        current_node = self.root
        for char in augmented_word:
            current_node = current_node.add_child(char)
        current_node.set_is_end_of_word(True)

    def check_word(self, word: str) -> bool:
        """
        Checks if a word is in the GADDAG.

        :param word: The word to check
        :type word: str
        :return: bool
        """
        word = word.lower()
        for i in range(len(word)):
            left_part = word[:i][::-1]
            right_part = word[i:]
            augmented_word = left_part + '+' + right_part
            if self._search(augmented_word):
                return True
        return False

    def _search(self, augmented_word: str) -> bool:
        """
        Searches for an augmented word in the GADDAG.

        :param augmented_word: The augmented word to search
        :type augmented_word: str
        :return: bool
        """
        current_node = self.root
        for char in augmented_word:
            if char not in current_node.get_children():
                return False
            current_node = current_node.get_child(char)
        return current_node.is_end_of_word()

    def contains_prefix(self, prefix: str) -> list[str]:
        """
        Returns a list of words that contain a given prefix.

        :param prefix: The prefix to search for
        :type prefix: str
        :return: list[str]
        """
        prefix = prefix.lower()
        return self._search_partial(prefix, mode="prefix")

    def contains_suffix(self, suffix: str) -> list[str]:
        """
        Returns a list of words that contain a given suffix.

        :param suffix: The suffix to search for
        :type suffix: str
        :return: list[str]
        """
        suffix = suffix.lower()
        return self._search_partial(suffix, mode="suffix")

    def contains_infix(self, infix: str) -> list[str]:
        """
        Returns a list of words that contain a given infix.

        :param infix: The infix to search for
        :type infix: str
        :return: list[str]
        """
        infix = infix.lower()
        return self._search_partial(infix, mode="infix")

    def _search_partial(self, part: str, mode: str) -> list[str]:
        """
        Searches for words that contain a given prefix, suffix, or infix.

        :param part: The part of the word to search for
        :type part: str
        :param mode: The mode of search ("prefix", "suffix", or "infix")
        :type mode: str
        :return: list[str]
        """
        words = set()
        current_node = self.root
        stack = [(current_node, "")]

        while stack:
            node, path = stack.pop()
            if node.is_end_of_word():
                original_word = path.replace("+", "")
                if mode == "prefix" and original_word.startswith(part):
                    words.add(original_word)
                elif mode == "suffix" and original_word.endswith(part):
                    words.add(original_word)
                elif mode == "infix" and part in original_word:
                    words.add(original_word)
            for char, child in node.get_children().items():
                stack.append((child, path + char))

        return list(words)
