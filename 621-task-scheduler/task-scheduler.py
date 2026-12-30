class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        tk = Counter(tasks)
        heap = []
        queue = deque([])
        for x in tk:
            heap.append(-tk[x])
        heapq.heapify(heap)
        time = 0
        while heap or queue:

            while queue and queue[0][1] <= time:
                heapq.heappush(heap, -queue[0][0]) 
                queue.popleft()
            time += 1 

            if heap:
                work = heapq.heappop(heap)
                work = -work
                if work - 1 > 0:
                    queue.append((work - 1, time + n ))
            # print(time, heap, queue)
        return time