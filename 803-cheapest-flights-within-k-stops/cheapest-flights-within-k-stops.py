class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        dist = [float('inf') for i in range(n)]
        dist[src] = 0 

        for i in range(k + 1):
            temp = dist.copy()
            for a, b, price in flights:
                if dist[a] != float('inf'):
                    temp[b] = min(temp[b], dist[a] + price)
            # print(temp)
            dist = temp 
        if dist[dst] == float('inf'):
            return -1 
        return dist[dst]