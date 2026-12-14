class Solution:
    def trap(self, height: List[int]) -> int:
        # n = len(height)
        # lm = [0] * n
        # rm = [0] * n
        # lm[0] = height[0]
        # rm[n-1] = height[n-1]
        # for i in range(1, n):
        #     lm[i] = max(height[i], lm[i-1])
        # for j in range(n-2,-1,-1):
        #     rm[j] = max(height[j], rm[j+1])
        # count = 0
        # for i in range(n):
        #     count += min(lm[i], rm[i]) - height[i]
        # return count
        n = len(height)
        lm = height[0]
        rm = height[n-1]
        l, r = 0, n-1
        count = 0
        while l < r:
            rm = max(rm, height[r])
            lm = max(lm, height[l])
            if lm < rm:
                count += min(lm,rm) - height[l]
                l += 1
            else:
                count += min(lm,rm) - height[r]
                r -= 1
        return count
            


        