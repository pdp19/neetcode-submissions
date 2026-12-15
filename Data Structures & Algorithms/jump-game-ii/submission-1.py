class Solution:
    def jump(self, nums: List[int]) -> int:
        # n = len(nums)
        # count = 0
        # l = 0
        # r = 0
        # while r < n-1:
        #     max_v = 0
        #     for i in range(l, r+1):
        #         max_v = max(max_v, nums[i] + i)
        #     l = r + 1
        #     r = max_v
        #     count += 1
        # return count
        count = 0
        farthest = 0
        end = 0
        n = len(nums)
        for i in range(n-1):
            farthest = max(farthest, i+nums[i])
            if i == end:
                count += 1
                end = farthest
        return count

        