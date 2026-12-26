
from functools import cache

class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # count = 0
        # n = len(nums)
        # def backtrack(i, total):
        #     nonlocal count
        #     if total == target:
        #         count += 1
        #         return 
        #     if total > target:
        #         return 
        #     for j in range(n):
        #         backtrack(j, total+nums[j])
        #     return count
        # return backtrack(0, 0)

        # 2nd witout nonlocal
        # n = len(nums)
        # @cache
        # def backtrack(total):
        #     if total == target:
        #         return 1
        #     if total > target:
        #         return 0
        #     count = 0
        #     for j in range(n):
        #         count += backtrack(total+nums[j])
        #     return count
        # return backtrack(0)

        # DP like coin change
        dp = [0] * (target+1)
        dp[0] = 1
        for i in range(1, target+1):
            for num in nums:
                if i >= num:
                    dp[i] += dp[i-num]
        return dp[target]