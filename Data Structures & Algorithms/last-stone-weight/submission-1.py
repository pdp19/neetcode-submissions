class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # heap = [-num for num in stones]
        # heapq.heapify(heap)
        # while len(heap) > 1:
        #     first = -heapq.heappop(heap)
        #     second = -heapq.heappop(heap)
        #     third = first - second
        #     if third:
        #         heapq.heappush(heap, -third)
        # return -heap[0] if len(heap) > 0 else 0 
        heap = [num for num in stones]
        heapq.heapify_max(heap)
        while len(heap) > 1:
            first = heapq.heappop_max(heap)
            second = heapq.heappop_max(heap)
            third = first - second
            if third:
                heapq.heappush_max(heap, third)
        return heap[0] if len(heap) > 0 else 0 
