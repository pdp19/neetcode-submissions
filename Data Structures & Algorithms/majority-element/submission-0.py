class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)//2
        temp = Counter(nums)
        for num in nums:
            if temp[num] > n:
                return num