class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # temp = set()
        # for num in nums:
        #     if num in temp:
        #         return num
        #     else:
        #         temp.add(num)
        n = len(nums)
        l, r = 1, n-1
        while l <= r:
            m = (l+r)//2
            lesser = 0
            for num in nums:
                if num <= m:
                    lesser += 1
            if lesser <= m:
                l = m + 1
            else:
                r = m - 1
        return l

            