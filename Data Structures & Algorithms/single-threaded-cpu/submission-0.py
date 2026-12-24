class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        heap = []
        heap2 = []
        for idx, task in enumerate(tasks):
            heapq.heappush(heap, (task[0], idx, task[1]))
        res = []
        time = 0
        while heap or heap2:
            if heap2 or time >= heap[0][0]:
                while heap and heap[0][0] <= time:
                    enq, idx, pro = heapq.heappop(heap)
                    heapq.heappush(heap2, (pro, idx))
                if heap2:
                    pro, idx = heapq.heappop(heap2)
                    res.append(idx)
                    time += pro
            else:
                time = heap[0][0]
        return res