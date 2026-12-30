class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # n = len(nums)
        # max_sum = float('-inf')
        # for l in range(n):
        #     curr_sum = nums[l]
        #     r = l + 1
        #     while r < n:
        #         curr_sum += nums[r]
        #         if abs(nums[l] - nums[r]) == k:
        #             max_sum = max(max_sum, curr_sum)
        #         r += 1
        # return max_sum if max_sum != float('-inf') else 0

        # Optimal 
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
            


