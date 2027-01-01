class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for i in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))
        
        start = k 
        distance = [float('inf') for i in range(n + 1)]
        distance[start] = 0 

        pq = [(0, start)]
        while pq:
            dist, node = heapq.heappop(pq)
            if dist > distance[node]:
                continue
            for nnode, dt in adj[node]:
                if distance[node] + dt < distance[nnode]:
                    distance[nnode] = distance[node] + dt 
                    heapq.heappush(pq, (distance[nnode], nnode))
        # print(distance)
        if max(distance[1:]) == float('inf'):
            return -1 
        return max(distance[1:])