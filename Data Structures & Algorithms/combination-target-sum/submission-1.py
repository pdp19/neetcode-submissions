class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(nums)
        temp = []
        def backtrack(i, total):
            if i >= n:
                return 
            if total > target:
                return 
            if total == target:
                res.append(temp[:])
                return 
            total += nums[i]
            temp.append(nums[i])
            backtrack(i, total)
            temp.pop()
            total -= nums[i]
            backtrack(i+1, total)
        backtrack(0,0)
        return res





















        # res = []
        # temp = set(nums)
        # queue = deque([nums[0]])
        # i = 0
        # while i < len(nums):
        #     total = 0
        #     stack = nums[:i+1]
        #     for i in range(len(stack)):
        #         curr = stack[i]
        #         temp1 = []
        #         while total <= target:
        #             total += curr
        #             temp1.append(curr)
        #         if total == target:
        #             res.append(temp1)
        #     i += 1
        # return res
                


