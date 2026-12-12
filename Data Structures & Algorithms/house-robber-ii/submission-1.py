class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return max(nums)
        # first = [0] * (n - 1)
        # second = [0] * (n - 1)
        # first[0] = nums[0]
        # first[1] = max(nums[0], nums[1])
        # second[0] = nums[1]
        # second[1] = max(nums[1], nums[2])
        f_dp1 = nums[0]
        f_dp2 = max(nums[0], nums[1])
        s_dp1 = nums[1]
        s_dp2 = max(nums[1], nums[2])
        for i in range(2, n-1):
            f_dp2, f_dp1 = max(f_dp2,  f_dp1 + nums[i]), f_dp2
            s_dp2, s_dp1 = max(s_dp2,  s_dp1 + nums[i+1]), s_dp2
            # first[i] = max(first[i-1],  first[i-2] + nums[i])
            # second[i] = max(second[i-1],  second[i-2] + nums[i+1])
        return max(f_dp2, s_dp2)