class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        queue = deque([])
        visited = set()
        ROWS = len(mat)
        COLS = len(mat[0])
        
        ans = [[0 for i in range(COLS)] for j in range(ROWS)]

        for i in range(ROWS):
            for j in range(COLS):
                if mat[i][j] == 0:
                    queue.append((0, i, j))
                    visited.add((i, j))
        
        while queue:
            dt, x, y = queue.popleft()
            for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nx = x + dx 
                ny = y + dy 
                if nx >= 0 and nx < ROWS and ny >= 0 and ny < COLS and (nx, ny) not in visited:
                    # print(x, y, nx, ny)
                    visited.add((nx, ny))
                    ans[nx][ny] = dt + 1
                    queue.append((dt + 1, nx, ny))
        return ans