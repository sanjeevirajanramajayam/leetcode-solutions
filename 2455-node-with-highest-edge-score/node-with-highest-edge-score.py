class Solution:
    def edgeScore(self, edges: list[int]) -> int:
        h = {}
        for i in range(len(edges)):
            h[edges[i]] = h.get(edges[i], 0) + i 
        ans = float('inf')
        sc = float('-inf')
        print(h)
        for node in h:
            # print(node, h[node], sc)
            if h[node] == sc:
                ans = min(ans, node)
            if h[node] > sc:
                sc = h[node]
                ans = node
        return ans