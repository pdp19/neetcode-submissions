class Solution:
    def numDecodings(self, s: str) -> int:
        # if s.startswith('0'):
        #     return 0
        # n = len(s)
        # if n < 2:
        #     return n
        # count = 0
        # dp = [0] * n
        # dp[0] = 1
        # dp[1] = int(s[1] != "0") + int("10" <= s[:2] <= "26")
        # for i in range(2, n):
        #     if "1" <= s[i] <= "9":
        #         dp[i] += dp[i-1]
        #     if "10" <= s[i-1:i+1] <= "26":
        #         dp[i] += dp[i-2]
        # return dp[n-1]

        if not s or s.startswith('0'):
            return 0
        n = len(s)
        dp1, dp2 = 1,1
        for i in range(1,n):
            temp = dp2 if s[i] != "0" else 0
            if "10" <= s[i-1:i+1] <= "26":
                temp += dp1
            dp1, dp2 = dp2, temp
        return dp2
