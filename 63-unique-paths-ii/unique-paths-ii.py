class Solution:
    def uniquePathsWithObstacles(self, ob: list[list[int]]) -> int:
        @cache
        def fn(i, j):
            if not(i >= 0 and i < len(ob) and j >=0 and j< len(ob[0])):
                return 0
            if ob[i][j] == 1:
                return 0
            if i == len(ob) - 1 and j == len(ob[0]) - 1:
                return 1


            
            return fn(i + 1, j) + fn(i, j + 1) 
        
        return fn(0, 0)