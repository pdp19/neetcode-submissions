class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        ns = len(s)
        nt = len(t)
        # dp = [[0]*(len(s)+1) for _ in range(len(t)+1)]
        # for j in range(ns+1):
        #     dp[0][j] = 1
        # for i in range(1, nt+1):
        #     for j in range(1, ns+1):
        #         dp[i][j] = dp[i][j-1]
        #         if t[i-1] == s[j-1]:
        #             dp[i][j] += dp[i-1][j-1] 
        # return dp[nt][ns]

        dp = [0] * (nt+1)
        dp[0] = 1
        for j in range(ns):
            for i in range(nt, 0, -1):
                if t[i-1] == s[j]:
                    dp[i] += dp[i-1]
        return dp[nt]