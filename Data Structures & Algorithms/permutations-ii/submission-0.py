class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        visited = set()
        def backtrack(temp):
            if len(temp) == n:
                res.append(temp[:])
                return
            seen = set()
            for j in range(n):
                if j not in visited and nums[j] not in seen:
                    temp.append(nums[j])
                    visited.add(j)
                    seen.add(nums[j])
                    backtrack(temp)
                    temp.pop()
                    visited.remove(j)
        backtrack([])
        return res