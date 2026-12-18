class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n1 = len(s)
        n2 = len(p)
        dp = [[False]*(n1+1) for _ in range(n2+1)]
        dp[0][0] = True
        for i in range(2, n2+1):
            if p[i-1] == "*":
                dp[i][0] = dp[i-2][0]
        for i in range(1, n2+1):
            for j in range(1, n1+1):
                if s[j-1] == p[i-1] or p[i-1] == ".":
                    dp[i][j] = dp[i-1][j-1]
                elif p[i-1] == "*":
                    dp[i][j] = dp[i-2][j]
                    if p[i-2] == "." or p[i-2] == s[j-1]:
                        dp[i][j] = dp[i][j] or dp[i][j-1]
        print(dp)
        return dp[n2][n1]
        