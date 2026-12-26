# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pruneTree(self, root: TreeNode | None) -> TreeNode | None:
        def dfs(root):
            if root == None:
                return None 
            
            left = dfs(root.left)
            right = dfs(root.right)

            if left and right:
                return True 
            
            if left:
                root.right = None 
                return True 
            
            if right:
                root.left = None 
                return True 
            
            if root.val == 1:
                root.left = None 
                root.right = None 
                return True 
            
            if root.val == 0:
                return False 
            return True

        if dfs(root):
            return root 
        else:
            return None 