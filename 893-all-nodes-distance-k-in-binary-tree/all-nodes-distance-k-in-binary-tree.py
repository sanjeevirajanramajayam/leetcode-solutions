# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parentMap = {}
        startNode = None
        def preorder(root, parent):
            nonlocal parentMap, startNode
            if root == None:
                return None
            if root.val == target.val:
                startNode = root
            if parent != -1:
                parentMap[root] = parent 
            preorder(root.left, root)
            preorder(root.right, root)
        
        preorder(root, -1)
        # print(startNode.val)
        q = deque([startNode])
        visited = set([startNode])
        while q and k > 0:
            for _ in range(len(q)):
                node = q.popleft()
                if node in parentMap and parentMap[node] not in visited:
                    q.append(parentMap[node])
                    visited.add(parentMap[node])
                if node.left and node.left not in visited:
                    q.append(node.left)
                    visited.add(node.left)
                if node.right and node.right not in visited:
                    q.append(node.right)
                    visited.add(node.right)
                # print([x.val for x in q])
            k -= 1
        return ([x.val for x in q])