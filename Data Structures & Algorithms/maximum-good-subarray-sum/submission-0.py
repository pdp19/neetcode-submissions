class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # n = len(nums)
        # l,r = 0, n-1
        # # l = 0
        # max_sum = float('-inf')
        # curr_sum = 0
        # # for r in range(1, n):
        # while r < n and l < r:
        #     if abs(nums[l] - nums[r]) == k:
        #         max_sum = max(max_sum, sum(nums[l:r+1]))
        #         r += 1
        #     else:
        #         while l < r and abs(nums[l] - nums[r]) != k:
        #             l += 1
        #             print(l, max_sum)
        #     print(l, r, max_sum)
        # return max_sum

        n = len(nums)
        temp = {}
        curr_sum = 0
        max_sum = float('-inf')
        for i in range(n):
            curr_sum += nums[i] 
            if nums[i] - k in temp:
                max_sum = max(max_sum, curr_sum - temp[nums[i] - k])
            if nums[i] + k in temp:
                max_sum = max(max_sum, curr_sum - temp[nums[i] + k])
            temp[nums[i]] = min(temp.get(nums[i], float('inf')), curr_sum - nums[i])
        return max_sum if max_sum != float('-inf') else 0
            


