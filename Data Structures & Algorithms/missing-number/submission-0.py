class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        temp = sum(nums)
        n = len(nums)
        total = (n * (n+1)) / 2
        return int(total - temp)
        