class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        l = 0
        r = 0
        while r < n-1:
            max_v = 0
            print(f"l: {l}, r: {r}")
            for i in range(l, r+1):
                max_v = max(max_v, nums[i] + i)
            l = r + 1
            r = max_v
            count += 1
            print(f"l: {l}, r: {r}, count: {count}")
        return count


        