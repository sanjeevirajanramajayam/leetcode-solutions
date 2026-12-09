class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        dist = [float('inf') for i in range(n)]
        dist[src] = 0
        for _ in range(k + 1):
            copy = dist.copy()
            for a, b, price in flights:
                if copy[a] == float('inf'):
                    continue 
                copy[b] = min(copy[b], dist[a] + price)
            # print(copy)
            dist = copy 
        if dist[dst] == float('inf'):
            return -1 
        return dist[dst]
        