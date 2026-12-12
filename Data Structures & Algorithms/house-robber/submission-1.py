class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return nums[0]
        # dp = [0] * len(nums)
        # dp[0] = nums[0]
        # dp[1] = max(nums[1], nums[0])
        dp1 = nums[0]
        dp2 = max(nums[1], nums[0])
        for i in range(2, n):
            dp2, dp1 = max(dp2, dp1+nums[i]), dp2
            # temp = max(dp2, dp1+nums[i])
            # dp1 = dp2
            # dp2 = temp
        # print(dp)
        # return dp[n-1]
        return dp2