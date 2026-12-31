# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        i = 0
        def fn(bound):
            nonlocal i 
            if i == len(preorder):
                return None
            if preorder[i] > bound:
                return None
            node = TreeNode(preorder[i])
            i += 1
            node.left = fn(node.val)
            node.right = fn(bound)
            return node 
        return fn(float('inf'))