class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        visited = set()
        def dfs(path):
            if len(path) == n:
                res.append(path[:])
                return 
            for j in range(n):
                if nums[j] not in visited:
                    visited.add(nums[j])
                    path.append(nums[j])
                    dfs(path)
                    path.pop()
                    visited.remove(nums[j])
        dfs([])
        return res