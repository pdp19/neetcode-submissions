class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # return Counter(nums).most_common()[-1][0]
        res = 0
        for num in nums:
            res ^= num
        return res

