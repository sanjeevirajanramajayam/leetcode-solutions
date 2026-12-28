# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def fn(root):
            if not root:
                return 

            if root.val == p.val:
                return root 

            if root.val == q.val:
                return root 

            left = fn(root.left)
            right = fn(root.right)

            if left and right:
                return root

            if not left:
                return right 

            if not right:
                return left 
            
            return 
        
        return fn(root)
