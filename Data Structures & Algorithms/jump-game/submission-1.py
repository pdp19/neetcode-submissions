class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # l = 0
        # n = len(nums) - 1
        # while l < n:
        #     if nums[l] == 0 and l != n:
        #         return False
        #     l += nums[l]
        # return True
        far = 0
        n = len(nums)
        for i in range(n):
            if i > far:
                return False
            far = max(far, i + nums[i])
            if far >= n-1:
                return True
        return False