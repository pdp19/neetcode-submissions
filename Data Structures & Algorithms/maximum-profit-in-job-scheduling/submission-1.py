class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x:(x[0], x[2]))
        heap = []
        total = 0
        max_profit = 0
        for start, end, pro in jobs:
            while heap and heap[0][0] <= start:
                end_time, total = heapq.heappop(heap)
                max_profit = max(max_profit, total)
            heapq.heappush(heap, (end, max_profit+pro))
        
        while heap:
            end_time, total = heapq.heappop(heap)
            max_profit = max(max_profit, total)
        return max_profit