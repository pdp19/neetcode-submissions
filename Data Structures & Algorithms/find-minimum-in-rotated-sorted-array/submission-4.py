class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        # min_ = float('inf')
        while l < r:
            m = (l+r)//2
            # min_ = min(min_, nums[m])
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        # return min_
        return nums[l]