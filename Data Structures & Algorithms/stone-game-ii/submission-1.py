from functools import cache
class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        alice = 0
        bob = 0 
        M = 1
        n = len(piles)
        @cache
        def backtrack(i, M, alice):
            best = 0 if alice else float('inf')
            if i == n:
                return 0
            total = 0
            for x in range(1, min(2*M, n-i)+1):
                total += piles[i+x-1]
                if alice:
                    best = max(best, total + backtrack(i+x, max(M, x), False))
                else:
                    best = min(best, backtrack(i+x, max(M, x), True))
            return best
        return backtrack(0, 1, True)
