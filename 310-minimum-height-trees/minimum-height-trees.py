class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        if n == 1:
            return [0]
        
        adj = [[] for i in range(n)]
        edge_cnt = defaultdict(int)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
            edge_cnt[a] += 1 
            edge_cnt[b] += 1
        leaves = []
        for i in range(n):
            if len(adj[i]) == 1:
                leaves.append(i)
        
        
        while leaves:
            if n <= 2:
                return leaves

            new_leaves = []

            for i in range(len(leaves)):
                for nnode in adj[leaves[i]]:
                    edge_cnt[nnode] -= 1

                    if edge_cnt[nnode] == 1:
                        new_leaves.append(nnode)

                n -= 1

            leaves = new_leaves
