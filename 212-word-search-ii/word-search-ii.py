class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        # Build Trie using nested dicts; store the full word at '#'
        root = {}
        for word in words:
            node = root
            for ch in word:
                node = node.setdefault(ch, {})
            node["#"] = word

        ROWS, COLS = len(board), len(board[0])
        ans = []

        def dfs(i, j, parent):
            ch = board[i][j]
            curr = parent[ch]

            # Found a complete word
            if "#" in curr:
                ans.append(curr.pop("#"))  # pop prevents duplicate entries

            # Mark cell as visited in-place (faster than a visited set)
            board[i][j] = "*"

            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < ROWS and 0 <= nj < COLS and board[ni][nj] in curr:
                    dfs(ni, nj, curr)

            # Restore cell
            board[i][j] = ch

            # Optimization: prune leaf nodes so we don't re-search dead paths
            if not curr:
                parent.pop(ch)

        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] in root:
                    dfs(i, j, root)

        return ans