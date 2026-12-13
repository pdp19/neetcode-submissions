class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[0]*m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if text1[j] == text2[i]:
                    dp[i][j] = (dp[i-1][j-1]  if i > 0 and j > 0 else 0) + 1
                else:
                     dp[i][j] = max(dp[i-1][j] if i > 0 else 0, dp[i][j-1] if j > 0 else 0)
        return dp[n-1][m-1]