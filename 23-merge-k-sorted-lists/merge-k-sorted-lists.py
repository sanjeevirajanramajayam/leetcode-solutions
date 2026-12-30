# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        dummyNode = ListNode(-1)
        head = dummyNode 
        curr = dummyNode
        heap = []
        cnt = 0
        for l in lists:
            if l:
                heapq.heappush(heap, (l.val, cnt, l))
            cnt += 1
        
        while heap:
            val, cnt, node = heapq.heappop(heap)
            curr.next = node 
            curr = curr.next

            if node.next:
                # cnt += 1
                heapq.heappush(heap, (node.next.val, cnt, node.next))
            
        return head.next

        # print(heap)