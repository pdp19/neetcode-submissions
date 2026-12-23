class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap = []
        n = len(arr)
        for num in arr:
            heapq.heappush(heap, (abs(num-x), x, num))
        res = []
        while heap and len(heap) > n-k:
            val = heapq.heappop(heap)[2]
            res.append(val)
        return sorted(res)