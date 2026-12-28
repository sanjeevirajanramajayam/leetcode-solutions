# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        def fn(node, key):
            if node == None:
                return 
            # print(node.val, key)
            if key > node.val:
                node.right = fn(node.right, key)
            elif key < node.val:
                node.left = fn(node.left, key)
            else:
                if node.right and node.left:
                    curr = node.right
                    while curr.left:
                        curr = curr.left
                    temp = curr.val 
                    node.right = fn(node.right, curr.val)
                    node.val = temp
                    return node
                elif node.left:
                    return node.left
                elif node.right:
                    return node.right 
                else:
                    return
            return node
        return fn(root, key)