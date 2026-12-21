class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # n = len(nums)
        # temp = nums[:k]
        # for i in range(k, n):
        #     print(temp)
        #     temp = temp[i-k+1:i+1]
        #     if nums[i] in temp:
        #         return True
        # return False

        n = len(nums)
        temp = defaultdict()
        for i,num in enumerate(nums):
            if num in temp:
                idx = temp[num]
                if abs(i-idx) <= k:
                    return True
                else:
                    temp[num] = i
            else:
                temp[num] = i
        return False
