class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return max(nums)
        first = [0] * (n - 1)
        second = [0] * (n - 1)
        first[0] = nums[0]
        first[1] = max(nums[0], nums[1])
        second[0] = nums[1]
        second[1] = max(nums[1], nums[2])
        for i in range(2, n-1):
            first[i] = max(first[i-1],  first[i-2] + nums[i])
            second[i] = max(second[i-1],  second[i-2] + nums[i+1])
        print(first)
        print(second)
        return max(first[n-2], second[n-2])