class Solution:
    def longestCycle(self, edges: list[int]) -> int:
        visited = set()
        ans = -1

        for i in range(len(edges)):
            if i in visited:
                continue 
            curr = i
            position = {}
            path = []
            while curr != -1 and curr not in visited:
                if curr in position:
                    cycle_start = position[curr]
                    ans = max(ans, len(path[cycle_start:]))
                    break
                position[curr] = len(path)
                path.append(curr)
                curr = edges[curr]
            visited.update(path)
        return ans