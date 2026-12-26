class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # n = len(nums)
        # def backtrack(i, total):
        #     count = 0
        #     if total == k:
        #         count += 1
        #     for j in range(i, n):
        #         count += backtrack(j+1, total+nums[j])
        #     return count
        # return backtrack(0,0)

        n = len(nums)
        temp = {0:1}
        prefix = 0
        count = 0
        for num in nums:
            prefix += num
            count += temp.get(prefix-k, 0)
            temp[prefix] = temp.get(prefix, 0) + 1
        return count