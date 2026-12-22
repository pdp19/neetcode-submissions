class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        n = len(trips)
        trips.sort(key=lambda x:x[1])
        curr_count = 0
        heap = []
        for count, src, dst in trips:
            while heap and heap[0][0] <= src:
                curr_count -= heapq.heappop(heap)[1]
            curr_count += count
            if curr_count > capacity:
                return False
            heapq.heappush(heap, (dst, count))
        return True
