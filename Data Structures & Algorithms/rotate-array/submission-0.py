class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        l = 0
        while l < n:
            k %= n - l
            if k == 0:
                break
            r = n - k
            while r < n:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r += 1