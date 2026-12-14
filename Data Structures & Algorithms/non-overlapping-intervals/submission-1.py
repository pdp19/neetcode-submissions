class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        count = 0
        n = len(intervals)
        ps, pe = intervals[0]
        for i in range(1, n):
            s,e = intervals[i]
            if pe > s:
                count += 1
            else:
                pe = e
        return count