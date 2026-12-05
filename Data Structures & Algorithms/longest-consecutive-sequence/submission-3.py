class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_c = 0
        temp = set(nums)
        for num in temp:
            if num-1 not in temp:
                c = 1
                n = num
                while n+1 in temp:
                    c += 1
                    n = n+1
                max_c = max(max_c, c)
        return max_c
        