class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        total = sum(nums)
        max_ = max(nums)
        n = len(nums)
        min_ = float('inf')
        l,r = max_, total
        def canSplit(max_sum):
            curr = 0
            j = 1
            for i in range(n):
                if curr + nums[i] > max_sum:
                    curr = nums[i]
                    j += 1
                else:
                    curr += nums[i]
            return j <= k
        while l <= r:
            m = (l+r)//2
            if canSplit(m):
                r = m - 1
            else:
                l = m + 1
        return l