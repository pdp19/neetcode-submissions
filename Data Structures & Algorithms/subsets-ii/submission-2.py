class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        nums.sort()
        def backtrack(i, path):
            if i == n:
                res.append(path[:])
                return
            res.append(path[:])
            for j in range(i, n):
                if j > i and nums[j] == nums[j-1]:
                    continue
                path.append(nums[j])
                backtrack(j+1, path)
                path.pop()
        backtrack(0,[])
        # return [list(x) for x in set(map(tuple, res))]
        return res