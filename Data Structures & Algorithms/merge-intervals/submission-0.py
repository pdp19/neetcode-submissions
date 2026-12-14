class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        n = len(intervals)
        res = [intervals[0]]
        for i in range(1,n):
            start, end = intervals[i]
            prev_s, prev_e = res[-1]
            if start <= prev_e:
                res.pop()
                res.append([min(start,prev_s), max(end,prev_e)])
            else:
                res.append([start, end])
        return res