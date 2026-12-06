class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        adjList = [[] for i in range(n)]

        for a, b, t in roads:
            adjList[a].append([b, t])
            adjList[b].append([a, t])
        
        # print(adjList)
        dt = [float('inf') for i in range(n)]
        dt[0] = 0
        pq = [(0, 0)]
        ways = [0 for i in range(n)]
        ways[0] = 1
        while pq:
            dist, node = heapq.heappop(pq)
            if dist > dt[node]:
                continue
            for nnode, d in adjList[node]:
                if dt[node] + d < dt[nnode]:
                    dt[nnode] = dt[node] + d 
                    heapq.heappush(pq, (dt[nnode], nnode))
                    ways[nnode] = ways[node]
                elif dt[node] + d == dt[nnode]:
                    ways[nnode] += ways[node]
        # print(dt)
        # print(ways)
        return ways[-1] % (10 ** 9 + 7)