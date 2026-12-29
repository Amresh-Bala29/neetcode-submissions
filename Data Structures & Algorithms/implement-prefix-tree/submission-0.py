class PrefixTree:

    def __init__(self):
        self.children = [None] * 26
        self.endOfWord = False

    def insert(self, word: str) -> None:
        curr = self
        for char in word:
            index = ord(char) - ord("a")
            if curr.children[index]:
                curr = curr.children[index]
            else:
                new_prefix_tree = PrefixTree()
                curr.children[index] = new_prefix_tree
                curr = curr.children[index]
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        curr = self
        for char in word:
            index = ord(char) - ord("a")
            if not curr.children[index]:
                return False
            else:
                curr = curr.children[index]
        if curr.endOfWord:
            return True
        else:
            return False

    def startsWith(self, prefix: str) -> bool:
        curr = self
        for char in prefix:
            index = ord(char) - ord("a")
            if curr.children[index]:
                curr = curr.children[index]
            else:
                return False
        return True
        