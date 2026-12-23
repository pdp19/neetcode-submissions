class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # temp = Counter(nums)
        # print(temp)
        # n = len(nums)/3
        # res = []
        # for key, val in temp.items():
        #     if val > n:
        #         res.append(key)
        # return res

        # Boyer - Moore 
        c1, c2 = None, None
        count1, count2 = 0, 0
        for num in nums:
            if num == c1:
                count1 += 1
            elif num == c2:
                count2 += 1
            elif count1 == 0:
                c1 = num
                count1 = 1
            elif count2 == 0:
                c2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1
        res = []
        if nums.count(c1) > len(nums) // 3:
            res.append(c1)
        if nums.count(c2) > len(nums) // 3:
            res.append(c2)   
        return res
        