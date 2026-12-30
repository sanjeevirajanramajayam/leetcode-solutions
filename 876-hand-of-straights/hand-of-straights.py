class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        heap = []

        c = Counter(hand)
        for num in c:
            heapq.heappush(heap, (num, c[num]))
        
        while heap:
            num, cnum = heap[0]
            for i in range(num, num + groupSize):
                if i not in c:
                    return False 
                c[i] -= 1 
                if c[i] == 0:
                    if heap[0][0] != i:
                        return False 
                    heapq.heappop(heap)
                # print(i, heap, c)
        return True