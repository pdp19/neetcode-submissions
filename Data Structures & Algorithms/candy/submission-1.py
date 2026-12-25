class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        dp = [0] * n
        dp[0] = 1
        for i in range(1,n):
            if ratings[i] > ratings[i-1]:
                dp[i] = dp[i-1] + 1
            elif ratings[i] == ratings[i-1]:
                dp[i] = 1
            else:
                dp[i] = 1
        for i in range(n-2,-1,-1):
            if ratings[i] > ratings[i+1]:
                if dp[i] <= dp[i+1]:
                    dp[i] = dp[i+1] + 1
        return sum(dp)