class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(nums)
        nums.sort()
        def backtrack(i, temp):
            if len(temp) == 4:
                if sum(temp) == target:
                    res.append(temp[:])
                return
            for j in range(i, n):
                if j > i and nums[j] == nums[j-1]:
                    continue
                temp.append(nums[j])
                backtrack(j+1, temp)
                temp.pop()
        backtrack(0, [])
        return res