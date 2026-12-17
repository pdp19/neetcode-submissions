class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # count = 0
        # n = len(nums)
        # def backtrack(i, total):
        #     nonlocal count
        #     if i == n:
        #         if total == target:
        #             count += 1
        #         return 
        #     backtrack(i+1, total + nums[i])
        #     backtrack(i+1, total - nums[i])
        # backtrack(0, 0)
        # return count
        dp = {0: 1}
        for num in nums:
            temp = defaultdict(int)
            for total, count in dp.items():
                temp[total + num] += count
                temp[total - num] += count
            dp = temp
        return dp.get(target, 0)