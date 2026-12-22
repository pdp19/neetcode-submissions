class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        target = total // 2
        dp = {0}
        for stone in stones:
            temp = set()
            for val in dp:
                if val + stone <= target:
                    temp.add(val+stone)
            dp.update(temp)
        return total - 2 * max(dp)





        # prev = stones[0]
        # n = len(stones)
        # for i in range(1, n):
        #     prev = abs(stones[i]-prev)
        #     print(prev)
        # return prev
        # heap = [-num for num in stones]
        # heapq.heapify(heap)
        # while len(heap) > 1:
        #     first = -heapq.heappop(heap)
        #     second = -heapq.heappop(heap)
        #     new = first - second
        #     if new:
        #         heapq.heappush(heap, -new)
        # return -heap[0] if len(heap) > 0 else 0