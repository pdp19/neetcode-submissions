class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        start = newInterval[0]
        end = newInterval[1]
        for idx, (i,j) in enumerate(intervals):
            if end < i:
                res.append([start,end])
                res.extend(intervals[idx:])
                return res
            elif start <= j:
                start = min(i, start)
                end = max(j, end)
            else:
                res.append([i,j])
        res.append([start,end])
        return res