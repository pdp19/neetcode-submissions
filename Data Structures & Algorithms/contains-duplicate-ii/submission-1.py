class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        temp = set()
        for i in range(n):
            if nums[i] in temp:
                return True
            temp.add(nums[i])
            if len(temp) > k:
                temp.remove(nums[i-k])
        return False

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
