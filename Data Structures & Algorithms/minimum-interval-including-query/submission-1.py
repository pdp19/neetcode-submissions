class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # n = len(intervals)
        # intervals.sort(key=lambda x: x[1]-x[0]+1)
        # res = []
        # for query in queries:
        #     min_ = float('inf')
        #     for l,r in intervals:
        #         if l <= query <= r:
        #             min_ = min(min_, r-l+1)
        #     res.append(min_ if min_ != float('inf') else -1)
        # return res
        n = len(intervals)
        intervals.sort(key=lambda x: x[0])
        heap = []
        i = 0
        res = {}
        for q in sorted(queries):
            while i < n and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(heap, (r-l+1, r))
                i += 1
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            res[q] = heap[0][0] if heap else -1
        return [res[q] for q in queries]
