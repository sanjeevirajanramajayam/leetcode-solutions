class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        dist1 = [-1 ] * len(edges)
        dist2 = [-1 ] * len(edges)

        d = 0
        curr = node1 
        while curr != -1 and dist1[curr] == -1:
            dist1[curr] = d 
            d += 1 
            curr = edges[curr]

        d = 0
        curr = node2 
        while curr != -1 and dist2[curr] == -1:
            dist2[curr] = d 
            d += 1 
            curr = edges[curr]
        best = float('inf')
        ans = -1
        for i in range(len(edges)):
            if dist1[i] != -1 and dist2[i] != -1:
                maxDist = max(dist1[i], dist2[i])
                if best == maxDist:
                    ans = min(ans, i)
                if best > maxDist:
                    best = maxDist 
                    ans = i 
        return ans