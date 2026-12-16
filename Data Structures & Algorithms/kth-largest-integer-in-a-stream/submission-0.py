class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.max_len = k
        for num in nums:
            if len(self.heap) >= k:
                heapq.heappushpop(self.heap, num)
            else:
                heapq.heappush(self.heap, num)
        
    def add(self, val: int) -> int:
        if len(self.heap) >= self.max_len:
            heapq.heappushpop(self.heap, val)
        else:
            heapq.heappush(self.heap, val)
        return self.heap[0]

        
