class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = 1
        res = [1] * n
        for i in range(1, n):
            res[i] = prefix * nums[i-1]
            prefix = res[i]
        suffix = 1
        for i in range(n-2, -1, -1):
            suffix = suffix * nums[i+1]
            res[i] = res[i] * suffix
        return res
        # n = len(nums)
        # prefix = [1] * n
        # suffix = [1] * n
        # res = [1] * n
        # for i in range(1, n):
        #     prefix[i] = prefix[i-1] * nums[i-1]
        # # print(prefix)
        # for i in range(n-2, -1, -1):
        #     suffix[i] = suffix[i+1] * nums[i+1]
        # # print(suffix)
        # for i in range(n):
        #     res[i] = prefix[i] * suffix[i]
        # return res



        