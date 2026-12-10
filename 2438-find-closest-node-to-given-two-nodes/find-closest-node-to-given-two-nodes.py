class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        dist1 = [-1] * len(edges)
        dist2 = [-1] * len(edges)

        curr = node1 
        d = 0 

        while curr != -1 and dist1[curr] == -1:
            dist1[curr] = d 
            d += 1 
            curr = edges[curr]
        
        curr = node2 
        d = 0 

        while curr != -1 and dist2[curr] == -1:
            dist2[curr] = d 
            d += 1 
            curr = edges[curr]
        
        # dist1[node1] = 0 
        # dist2[node2] = 0
        
        ans = float('inf')
        currMin = float('inf')
        for i in range(len(edges)):
            if dist1[i] != -1 and dist2[i] != -1:
                distSum = max(dist1[i] ,dist2[i])
                if distSum == currMin:
                    ans = min(ans, i)
                if distSum < currMin:
                    currMin = distSum 
                    ans = i
        if ans == float('inf'):
            return -1
        return ans