class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)
        dp = [[0] * n for _ in range(n)]
        for i in range(n-2, 0, -1):
            for j in range(i, n-1):
                for k in range(i, j+1):
                    dp[i][j] = max(dp[i][j], dp[i][k-1] + nums[i-1] * nums[k] * nums[j+1] + dp[k+1][j])
        return dp[1][n-2]






















        # temp = nums[:]
        # res = 0
        # while temp:
        #     n = len(temp)
        #     max_ = 0
        #     temp1 = 0
        #     for i in range(n):
        #         prev = temp[i-1] if i > 0 else 1
        #         next_ = temp[i+1] if i < n-1 else 1
        #         num = temp[i]
        #         pro = num * prev * next_
        #         if pro > max_:
        #             max_ = pro
        #             temp1 = num
        #     print(max_, res, temp1)
        #     temp.remove(temp1)
        #     res += max_
        # return res

        