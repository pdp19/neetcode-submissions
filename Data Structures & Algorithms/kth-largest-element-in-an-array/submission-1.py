class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # n = len(nums)
        # find = n - k
        # heap = []
        # for num in nums:
        #     if len(heap) > find:
        #         heapq.heappushpop(heap, -num)
        #     else:
        #         heapq.heappush(heap, -num)
        # return -heapq.heappop(heap)
        n = len(nums)
        heap = []
        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
            else:
                heapq.heappushpop(heap, num)
        return heapq.heappop(heap)
        