# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        # ans = float('inf')
        if not root:
            return 0
        def dfs(root):
            # nonlocal ans
            if not root:
                return float('inf')
            
            if not root.left and not root.right:
                return 0
            
            left = 1 + dfs(root.left)
            right = 1 + dfs(root.right)
        
            return min(left, right)
        
        return 1 + dfs(root)
