class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        ans = 0 
        for x1, y1 in points:
            slopemap = defaultdict(set)
            for x2, y2 in points:
                slope = y2 - y1 
                div = x2 - x1 
                if div == 0:
                    slopemap[(0, x1)].add((x1, y1))
                    slopemap[(0, x1)].add((x2, y2))
                    ans = max(ans, len(slopemap[(0, x1)]))
                else:
                    slopemap[slope / div].add((x1, y1))
                    slopemap[slope / div].add((x2, y2))
                    ans = max(ans, len(slopemap[slope / div]))
        # print(slopemap)
        return ans