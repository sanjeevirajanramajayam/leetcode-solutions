class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        class TrieNode:
            def __init__(self):
                self.children = [None] * 26
                self.isEnd = False
        visited = set()
        class Trie:
            def __init__(self):
                self.root = TrieNode()
            
            def insert(self, word):
                curr = self.root 
                for ch in word:
                    if curr.children[ord(ch) - 97] == None:
                        curr.children[ord(ch) - 97] = TrieNode()
                    curr = curr.children[ord(ch) - 97] 
                curr.isEnd = True 
        ROWS = len(board)
        COLS = len(board[0])
        t = Trie()
        words = set(words)
        for word in words:
            t.insert(word)
        ans = []
        def dfs(i, j, node, currentWord):
            nonlocal ans
            if not (i >= 0 and i < ROWS and j >= 0 and j < COLS and node.children[(ord(board[i][j]) - 97)] is not None and (i, j) not in visited):
                return
            
            currentWord += board[i][j]
            nnode = node.children[(ord(board[i][j]) - 97)]
            if nnode.isEnd:
                ans.append(currentWord)
                nnode.isEnd = False
            visited.add((i, j))
            dfs(i + 1, j, nnode, currentWord)
            dfs(i, j + 1, nnode, currentWord)
            dfs(i - 1, j, nnode, currentWord)
            dfs(i, j - 1, nnode, currentWord)
            visited.remove((i, j))
        for i in range(ROWS):
            for j in range(COLS):
                dfs(i, j, t.root, "")
        return ans