# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        q = deque([(root, 0)]) 
        ans = []
        while q:
            ans.append([])
            for _ in range(len(q)):
                node, ind = q.popleft()
                ans[-1].append((node, ind))
                if node.left:
                    q.append((node.left, 2* ind + 1))
                if node.right:
                    q.append((node.right, 2*ind + 2))
        # print([(x[0].val, x[1]) for x in ans])
        # print(ans)
        res = 0
        for level in ans:
            mini = float('inf')
            maxi = float('-inf')
            for node, ind in level:
                # print(node.val, ind)
                mini = min(mini, ind)
                maxi = max(maxi, ind)

            res = max(res, maxi - mini)
        

        return res + 1