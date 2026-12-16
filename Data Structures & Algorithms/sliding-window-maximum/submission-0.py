class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        res = []
        max_val = max(nums[:k])
        res.append(max_val)
        for i in range(k, n):
            add = nums[i]
            remove = nums[i-k]
            if remove >= max_val:
                max_val = max(nums[i-k+1:i+1])
                res.append(max_val)
            else:
                max_val = max(max_val, nums[i])
                res.append(max_val)
        return res
        