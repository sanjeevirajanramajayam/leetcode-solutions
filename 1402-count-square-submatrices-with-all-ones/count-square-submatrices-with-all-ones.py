class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        ans = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 1:
                    # ans += 1
                    if i - 1 >= 0 and j - 1 >= 0:
                        matrix[i][j] = 1 + min(matrix[i - 1][j], matrix[i - 1][j - 1], matrix[i][j - 1])
                        # ans += 1 
                ans += matrix[i][j]
        return ans