class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEndofWord = False
    
    def insert(self, word):
        curr = self
        for char in word:
            if char not in curr.children:
                new_node = TrieNode()
                curr.children[char] = new_node
                curr = new_node
            else:
                curr = curr.children[char]
        curr.isEndofWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            root.insert(w)
        
        rows, cols = len(board) - 1, len(board[0]) - 1
        res, visited = set(), set()

        def dfs(r,c, node, word):
            if (r<0 or c<0 or r > rows or c > cols or (r,c) in visited or board[r][c] not in node.children):
                return
            visited.add((r,c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.isEndofWord:
                res.add(word)
            
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            visited.remove((r,c))
        
        for r in range(rows + 1):
            for c in range(cols + 1):
                dfs(r,c, root, "")
        return list(res)
