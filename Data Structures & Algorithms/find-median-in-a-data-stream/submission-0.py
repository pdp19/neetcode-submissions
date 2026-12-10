class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        
    def addNum(self, num: int) -> None:
        if not self.min_heap:
            heapq.heappush(self.min_heap, num)
        elif num <= self.min_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        if len(self.min_heap) > len(self.max_heap) + 1:
            temp = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -temp)
        elif len(self.min_heap) + 1 < len(self.max_heap):
            temp = heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, -temp)
        
    def findMedian(self) -> float:
        if len(self.min_heap) == len(self.max_heap):
            return float(self.min_heap[0] - self.max_heap[0]) / 2
        elif len(self.min_heap) > len(self.max_heap):
            return self.min_heap[0]
        else:
            return -self.max_heap[0]
        
        