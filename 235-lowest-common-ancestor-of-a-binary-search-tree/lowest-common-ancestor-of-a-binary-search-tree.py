# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def fn(node):
            if node == None:
                return None 
            if node.val == p.val:
                return node
            
            if node.val == q.val:
                return node 
            left = fn(node.left)
            right = fn(node.right)
            # print(node.val, left, right)
            if left is not None and right is not None:
                return node 
            
            if left is not None:
                return left 
            
            if right is not None:
                return right
            

            
            return None
        return fn(root)
            