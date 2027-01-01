class Solution:
    def criticalConnections(self, n: int, connections: list[list[int]]) -> list[list[int]]:
        tin = [0 for i in range(n)]
        low = [0 for i in range(n)]
        timer = 0

        adjList = [[] for i in range(n)]

        for a, b in connections:
            adjList[a].append(b)
            adjList[b].append(a)
        
        ans = []
        visited = set()

        def dfs(node, parent):
            nonlocal timer
            tin[node] = low[node] = timer 
            timer += 1
            for nnode in adjList[node]:
                if nnode == parent:
                    continue
                if nnode not in visited:
                    visited.add(nnode)
                    dfs(nnode, node)
                    if low[nnode] > tin[node]:
                        ans.append([node, nnode])
                    low[node] = min(low[node], low[nnode])
                else:
                    low[node] = min(low[node], low[nnode])
            # ans.append([nnode, node])
        
        dfs(0, -1)

        return ans