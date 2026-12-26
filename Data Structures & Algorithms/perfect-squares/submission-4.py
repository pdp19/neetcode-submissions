class Solution:
    def numSquares(self, n: int) -> int:
        # count = 0
        # def backtrack(i, temp):
        #     nonlocal count
        #     if temp and sum(temp) == n:
        #         count = len(temp)
        #         return 
        #     if temp and sum(temp) > n:
        #         return
        #     for j in range(i, n+1):
        #         if math.sqrt(j) ** 2 == j:
        #             temp.append(j)
        #             backtrack(j, temp)
        #             temp.pop()
        # backtrack(1, [])
        # return count

        # def backtrack(i, total, temp):
        #     count = float('inf')
        #     if total == n:
        #         return len(temp)
        #     if total > n:
        #         return float('inf')
        #     for j in range(i, n+1):
        #         if math.isqrt(j) ** 2 == j:
        #             temp.append(j)
        #             count = min(count, backtrack(j, total+j, temp))
        #             temp.pop()
        #     return count
        # return backtrack(1, 0, [])

        # def backtrack(i, total):
        #     count = float('inf')
        #     if total == n:
        #         return 0
        #     if total > n:
        #         return float('inf')
        #     for j in range(i, n+1):
        #         if math.isqrt(j) ** 2 == j:
        #             count = min(count, 1 + backtrack(j, total+j))
        #     return count
        # return backtrack(1, 0)


        # DP
        dp = [float('inf')] * (n+1)
        dp[0] = 0
        for i in range(1, n+1):
            for j in range(1, math.isqrt(i)+1):
                dp[i] = min(dp[i], 1 + dp[i-j*j])
        return dp[n]