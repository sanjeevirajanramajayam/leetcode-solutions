"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return root
        curr = root 
        next = root.left

        while curr and next:
            # if curr.right:
            curr.left.next = curr.right
            while curr.next:
                curr.right.next = curr.next.left
                curr = curr.next
                curr.left.next = curr.right
            curr = next 
            next = curr.left
        return root