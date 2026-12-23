class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        temp = Counter(nums)
        print(temp)
        n = len(nums)/3
        res = []
        for key, val in temp.items():
            if val > n:
                res.append(key)
        return res
        