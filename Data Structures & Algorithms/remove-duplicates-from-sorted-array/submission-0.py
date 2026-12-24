class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # n = len(nums)
        # k = 0
        # l, r = 1, n-1
        # while l <= r:
        #     if nums[l] == nums[l-1]:
        #         nums[l], nums[r] = nums[r], nums[l]
        #         r -= 1
        #     if nums[l] > nums [l+1] and r > l:
        #         nums[l], nums[l+1] = nums[l+1], nums[l]
        #     l += 1
        #     print(nums)
        # return l
        
        n = len(nums)
        k = 1
        for i in range(1, n):
            if nums[i] != nums[k-1]:
                nums[k] = nums[i]
                k += 1
        return k


