class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        temp = 0
        l, r = 0, 1
        min_len = float('inf')
        for r in range(n):
            temp += nums[r]
            if temp >= target:
                while temp - nums[l] >= target:
                    temp -= nums[l]
                    l += 1
                length = r - l + 1
                min_len = min(min_len, length)
        return min_len if min_len != float('inf') else 0