class Solution:
    def integerBreak(self, n: int) -> int:
        # max_ = 0
        # for i in range(2, n+1):
        #     if n % i == 0:
        #         max_ = max(max_, (n//i)**i)
        #     else:
        #         q = n // i
        #         r = n % i
        #         max_ = max(max_, (q + 1) ** r * q ** (i - r))
        # return max_

        # DP
        # dp = [0] * (n + 1)
        # dp[1] = 1
        # for i in range(2, n + 1):
        #     for j in range(1, i):
        #         dp[i] = max(dp[i], j * (i - j), j * dp[i - j])
        # return dp[n]

        # Math
        if n <= 3:
            return n - 1
        res = 1
        while n > 4:
            res *= 3
            n -= 3
        return res * n