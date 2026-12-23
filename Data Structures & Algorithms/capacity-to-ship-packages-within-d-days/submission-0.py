class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        total = sum(weights)
        l, r = max(weights), total
        def ship(cap):
            used = 1
            curr = 0
            for w in weights:
                if curr + w > cap:
                    used += 1
                    curr = 0
                curr += w
            return used <= days
        while l < r:
            m = (l+r)//2
            if ship(m):
                r = m
            else:
                l = m + 1
        return l