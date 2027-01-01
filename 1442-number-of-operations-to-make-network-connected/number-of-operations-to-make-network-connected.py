class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        class DSU:
            def __init__(self):
                self.parent = [i for i in range(n)]
                self.size = [1 for i in range(n)]

            def findUParent(self, node):
                if self.parent[node] == node:
                    return node 
                self.parent[node] = self.findUParent(self.parent[node])
                return self.parent[node]
            
            def union(self, x, y):
                if self.findUParent(x) == self.findUParent(y):
                    return 1
                
                ux = self.findUParent(x)
                uy = self.findUParent(y)

                if self.size[ux] > self.size[uy]:
                    self.parent[uy] = ux 
                    self.size[uy] += self.size[ux]
                elif self.size[ux] < self.size[uy]:
                    self.parent[ux] = uy 
                    self.size[ux] += self.size[uy]
                else:
                    self.parent[ux] = uy 
                    self.size[ux] += self.size[uy]
                return 0
        dsu = DSU()
        extra = 0
        for a, b in connections:
            extra += dsu.union(a, b)
        cnt = 0 
        for i in range(len(dsu.parent)):
            if i == dsu.parent[i]:
                cnt += 1 
        if extra >= cnt - 1:
            return cnt - 1 
        else:
            return -1