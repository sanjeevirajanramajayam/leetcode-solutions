class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        newAdj = [[] for i in range(len(graph))]
        inorder = [0 for i in range(len(graph))]
        for i in range(len(graph)):
            for j in graph[i]:
                newAdj[j].append(i)
                inorder[i] += 1 
        queue = deque([])
        for i in range(len(inorder)):
            if inorder[i] == 0:
                queue.append(i)
        ans = []
        while queue:
            node = queue.popleft()
            ans.append(node)
            for nnode in newAdj[node]:
                inorder[nnode] -= 1
                if inorder[nnode] == 0:
                    queue.append(nnode)
        return sorted(ans)