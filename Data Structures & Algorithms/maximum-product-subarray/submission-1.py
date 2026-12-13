class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        c_max = nums[0]
        c_min = nums[0]
        res = nums[0]
        for i in range(1, n):
            num = nums[i]
            c_max, c_min= (max(num, c_max*num, c_min*num), min(num, c_max*num, c_min*num))
            res = max(res, c_max)
            # print(f"res: {res} c_max: {c_max}, c_min: {c_min}")
        return res 