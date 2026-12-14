class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        visited = set()
        # def dfs(path):
        #     if len(path) == n:
        #         res.append(path[:])
        #         return 
        #     for j in range(n):
        #         if nums[j] not in visited:
        #             visited.add(nums[j])
        #             path.append(nums[j])
        #             dfs(path)
        #             path.pop()
        #             visited.remove(nums[j])
        # dfs([])
        # return res
        # def dfs(i, path):
        #     visited.add(nums[i])
        #     path.append(nums[i])
        #     if len(path) == n:
        #         res.append(path[:])
        #     for j in range(n):
        #         if nums[j] not in visited:
        #             dfs(j, path)
        #     path.pop()
        #     visited.remove(nums[i])
        # for i in range(n):
        #     dfs(i, [])
        # return res
        def dfs(path):
            if len(path) == n:
                res.append(path[:])
                return
            else:
                for i in range(n):
                    if nums[i] not in visited:
                        path.append(nums[i])
                        visited.add(nums[i])
                        dfs(path)
                        path.pop()
                        visited.remove(nums[i])
        dfs([])
        return res
