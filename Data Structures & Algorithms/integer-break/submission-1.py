class Solution:
    def integerBreak(self, n: int) -> int:
        max_ = 0
        for i in range(2, n+1):
            if n % i == 0:
                max_ = max(max_, (n//i)**i)
            else:
                q = n // i
                r = n % i
                max_ = max(max_, (q + 1) ** r * q ** (i - r))
        return max_