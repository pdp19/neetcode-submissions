class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # n = len(s)
        # dp = [False] * (n)
        # dp[0] = True
        # i = 0
        # for j in range(1, n):
        #     if i + minJump <= j <= min(i + maxJump, n) and s[j] == '0':
        #         dp[j] = True
        #         i = j
        # return dp[n-1]

        n = len(s)
        dp = [False] * (n)
        dp[0] = True
        window = 0
        for j in range(1, n):
            if j >= minJump and dp[j-minJump]:
                window += 1
            if j > maxJump and dp[j-maxJump-1]:
                window -= 1
            if window > 0 and s[j] == '0':
                dp[j] = True
        return dp[n-1]