class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        ans = 0
        for x1, y1 in points:
            slopemap = {}
            for x2, y2 in points:
                if x1 == x2 and y1 == y2:
                    continue
                slope = y2 - y1 
                diff = x2 - x1

                if diff == 0:
                    slope = float('inf')
                else:
                    slope = slope / diff 
                slopemap[slope] = slopemap.get(slope, 0) + 1
                ans = max(ans, slopemap[slope])
        return ans + 1