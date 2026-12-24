class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        total = sum(nums)
        if total % k != 0:
            return False
        required = total // k
        visited = set()
        def backtrack(i, total, count):
            if count == k:
                return True
            if total == required:
                return backtrack(0,0, count + 1)
            if total > required:
                return False
            for j in range(i, n):
                if j not in visited:
                    visited.add(j)
                    if backtrack(j+1, total + nums[j], count):
                        return True
                    visited.remove(j)
                    if total == 0:
                        break
            return False
        return backtrack(0, 0, 0)



















        # l, r = 0, n-1
        # nums.sort(reverse=True)
        # def canPart(max_sum):
        #     curr = 0
        #     count = 1
        #     for i in range(n):
        #         if curr + nums[i] > max_sum:
        #             curr = nums[i]
        #             count += 1
        #         else:
        #             curr += nums[i]
        #     return count <= k
        # while l <= r:
        #     m = (l+r)//2
        #     if canPart(m):
        #         return True
        #     else:
        #         r = m -1
        # return False