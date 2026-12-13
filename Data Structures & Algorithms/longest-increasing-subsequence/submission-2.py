from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # n = len(nums)
        # dp = [1] * n
        # for i in range(1, n):
        #     for j in range(i):
        #         if nums[i] > nums[j]:
        #             dp[i] = max(dp[i], dp[j] + 1)
        # return max(dp)
        temp = []
        for num in nums:
            i = bisect_left(temp, num)
            if i == len(temp):
                temp.append(num)
            else:
                temp[i] = num
        return len(temp)