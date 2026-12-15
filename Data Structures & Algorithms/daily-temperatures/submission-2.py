class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # n = len(temperatures)
        # res = []
        # for i in range(n):
        #     l,r = i+1, n-1
        #     bFound = False
        #     while l <= r:
        #         if temperatures[l] > temperatures[i]:
        #             bFound = True
        #             res.append(l-i)
        #             break
        #         l += 1
        #     if not bFound:
        #         res.append(0)
        # return res
        n = len(temperatures)
        res = [0]*n
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                prev = stack.pop()
                res[prev] = i - prev
            stack.append(i)
        return res

