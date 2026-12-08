# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        ans = float('-inf')
        def fn(node):
            nonlocal ans
            if node == None:
                return 0
            
            lh = max(0, fn(node.left))
            rh = max(0, fn(node.right))
            # print(node.val, lh ,rh)
            ans = max(ans, lh + rh + node.val)
            return node.val + max(lh, rh)
        fn(root)
        return ans