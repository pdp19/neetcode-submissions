class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        while l <= r:
            m = (l+r)//2
            total = 0
            for pile in piles:
                if pile <= m:
                    total += 1
                else:
                    total += (pile+m-1)//m
            if total <= h:
                r = m - 1
            else:
                l = m + 1
        return l
