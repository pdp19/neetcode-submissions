class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [float('-inf')] * n
        post = [float('-inf')] * n
        curr = 0
        max_ = float('-inf')
        for i in range(n):
            curr += nums[i]
            max_ = max(curr, max_)
            pre[i] = max_
            # if curr < 0:
            #     curr = 0
        curr = 0
        max_ = float('-inf')
        for i in range(n-1,-1,-1):
            curr += nums[i]
            max_ = max(curr, max_)
            post[i] = max_
            # if curr < 0:
            #     curr = 0
        max_ = float('-inf')
        for i in range(n-1):
            num = pre[i] + post[i+1]
            max_ = max(max_,num)
        print(pre, post)
        curr = 0
        new_max = float('-inf')
        for num in nums:
            curr = max(num, curr + num)
            new_max = max(new_max, curr)
        return max(max_, new_max)

        # curr = 0
        # start_max = float('-inf')
        # max_ = float('-inf')
        # for num in nums:
        #     print(curr, max_)
        #     curr = curr + num
        #     max_ = max(max_, curr)
        #     if curr < 0:
        #         curr = 0
        # curr2 = 0
        # start_max2 = float('-inf')
        # max_2 = float('-inf')
        # print("Next")
        # for i in range(len(nums)-1,-1,-1):
        #     print(curr2, max_2)
        #     curr2 = curr2 + nums[i]
        #     max_2 = max(max_2, curr2)
        #     if curr2 < 0:
        #         curr2 = 0
        # print(max_, max_2, curr, curr2)
        # return max_

        # n = len(nums)
        # l, r = 0, n-1
        # curr = 0
        # max_ = float('-inf')
        # while l <= r:
        #     if nums[l] > nums[r]:
        #         curr += nums[l]
        #         max_ = max(max_, curr)
        #         l += 1
        #     else:
        #         curr += nums[r]
        #         max_ = max(max_, curr)
        #         r -= 1
        #     if curr < 0:
        #         curr = 0
        # return max_

