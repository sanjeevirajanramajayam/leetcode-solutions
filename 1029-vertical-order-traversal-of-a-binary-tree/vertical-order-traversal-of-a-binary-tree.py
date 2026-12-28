# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        q = deque([(root, 0, 0)]) 
        ans = []
        while q:
            ans.append([])
            for _ in range(len(q)):
                node, row, col = q.popleft()
                ans[-1].append((node, row, col))
                if node.left:
                    q.append((node.left, row + 1, col - 1))
                if node.right:
                    q.append((node.right, row + 1, col + 1))
        newAns = []
        for x in ans:
            for y in x:
                newAns.append(y)
        ans = newAns[:]
        # for x in ans:
            # for y
        # for x in ans:
            # print(x)
        ans.sort(key=lambda x: (x[2], x[1], x[0].val))
        # for x in ans:
        # print([(y[0].val, y[1], y[2]) for y in ans])
        res = []
        col = float('-inf')
        for x in ans:
            if x[2] != col:
                col = x[2]
                res.append([])
            res[-1].append(x[0].val)
        return res
