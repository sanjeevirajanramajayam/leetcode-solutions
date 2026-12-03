class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        ROWS = len(board)
        COLS = len(board[0])
        ans = []

        class TrieNode:
            def __init__(self):
                self.children = [None] * 26
                self.isEnd = False

        class Trie:
            def __init__(self):
                self.root = TrieNode()

            def insert(self, word):
                curr = self.root
                for char in word:
                    if curr.children[ord(char) - 97] is None:
                        curr.children[ord(char) - 97] = TrieNode()
                    curr = curr.children[ord(char) - 97]
                curr.isEnd = True 
        
        t = Trie()

        for word in words:
            t.insert(word)
                
        def dfs(x, y, currentWord, visited, node):
            if x < 0 or x >= ROWS or y < 0 or y >= COLS or (x, y) in visited:
                return

            if node.children[ord(board[x][y]) - 97] == None:
                return
            nonlocal ans 
            visited.add((x, y))
            currentWord += board[x][y]

            if node.children[ord(board[x][y]) - 97].isEnd:
                ans.append(currentWord)

            dfs(x, y + 1, currentWord, visited, node.children[ord(board[x][y]) - 97] )
            dfs(x, y - 1, currentWord, visited, node.children[ord(board[x][y]) - 97] )
            dfs(x + 1, y,  currentWord , visited, node.children[ord(board[x][y]) - 97] )
            dfs(x - 1, y,  currentWord, visited, node.children[ord(board[x][y]) - 97] )
            visited.remove((x, y))
        for i in range(ROWS):
            for j in range(COLS):
                visited = set()
                dfs(i, j, "", visited, t.root)
        return list(set(ans))