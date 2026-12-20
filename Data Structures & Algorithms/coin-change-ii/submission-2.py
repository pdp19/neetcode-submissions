class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # count = 0 
        # n = len(coins)
        # def backtrack(i, total):
        #     nonlocal count
        #     if total == amount:
        #         count += 1
        #         return 
        #     if total > amount:
        #         return
        #     for j in range(i, n):
        #         # total += coins[j]
        #         # backtrack(j, total)
        #         # total -= coins[j]
        #         # 2nd way
        #         backtrack(j, total+coins[j])
        # backtrack(0, 0)
        # return count

        # DP
        n = len(coins)
        dp = [0] * (amount+1)
        dp[0] = 1
        for coin in coins:
            for i in range(coin, amount+1):
                dp[i] += dp[i-coin]
        return dp[amount]

