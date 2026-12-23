class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        return Counter(nums).most_common()[0][0]
        # n = len(nums)//2
        # temp = Counter(nums).most_common()[]
        # for num in nums:
        #     if temp[num] > n:
        #         return num

        # Boyer Moore
        val = None
        count = 0
        for num in nums:
            if num == val:
                count += 1
            elif count == 0:
                val = num
                count = 1
            else:
                count -= 1
        return val