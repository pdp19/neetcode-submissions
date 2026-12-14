class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # n = len(nums)
        # res = []
        # visited = set()
        # def dfs(i, temp):
        #     res.append(temp[:])
        #     if len(temp) == n:
        #         return 
        #     for j in range(i, n):
        #         if nums[j] not in visited:
        #             temp.append(nums[j])
        #             visited.add(nums[j])
        #             dfs(j, temp)
        #             temp.pop()
        #             visited.remove(nums[j])
        # dfs(0, [])
        # return res
        # visited = set()
        n = len(nums)
        res = []
        def dfs(i, temp):
            res.append(temp[:])
            for j in range(i, n):
                temp.append(nums[j])
                dfs(j+1, temp)
                temp.pop()
        dfs(0, [])
        return res