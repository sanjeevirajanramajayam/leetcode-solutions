class Solution:
    def criticalConnections(self, n: int, connections: list[list[int]]) -> list[list[int]]:
        tin = [0 for i in range(n)]
        low = [0 for i in range(n)]
        adjList = [[] for i in range(n)]
        timer = 0 
        for a, b in connections:
            adjList[a].append(b)
            adjList[b].append(a)
        visited = set()
        ans = []
        def dfs(node, parent):
            nonlocal timer, ans
            tin[node] = low[node] = timer 
            timer += 1 
            visited.add(node)
            for nnode in adjList[node]:
                if nnode == parent:
                    continue
                if nnode in visited:
                    low[node] = min(low[node], low[nnode])
                else:
                    dfs(nnode, node)
                    if low[nnode] > tin[node]:
                        ans.append([node, nnode])
                    low[node] = min(low[node], low[nnode])
        dfs(0, -1)  
        return ans