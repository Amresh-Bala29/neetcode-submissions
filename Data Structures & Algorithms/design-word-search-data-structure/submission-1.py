class WordDictionary:

    def __init__(self):
        self.children = [None] * 26
        self.isEndofWord = False

    def addWord(self, word: str) -> None:
        curr = self
        for char in word:
            index = ord(char) - ord("a")
            if curr.children[index]:
                curr = curr.children[index]
            else:
                new_tree = WordDictionary()
                curr.children[index] = new_tree
                curr = new_tree
        curr.isEndofWord = True

    def search(self, word: str) -> bool:
        def dfs(j, node):
            curr = node
            for i in range(j, len(word)):
                char = word[i]
                index = ord(char) - ord("a")
                if char == ".":
                    for child in curr.children:
                        if not child:
                            continue
                        else:
                            explore = dfs(i + 1, child)
                            if explore:
                                return True
                    return False
                else:
                    if curr.children[index]:
                        curr = curr.children[index]
                    else:
                        return False
            return curr.isEndofWord
        if not word:
            return True
        return dfs(0, self)








