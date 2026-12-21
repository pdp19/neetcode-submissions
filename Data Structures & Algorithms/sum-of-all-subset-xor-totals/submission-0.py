class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        def backtrack(i,total):
            nonlocal res
            res += total
            for j in range(i,n):
                backtrack(j+1, total^nums[j])
        backtrack(0,0)
        return res