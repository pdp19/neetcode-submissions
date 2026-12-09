class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # l = 0
        # n = len(s)
        # temp = Counter(t)
        # temp1 = {}
        # sub = ""
        # min_length = float('inf')
        # for r in range(n):
        #     temp1[s[r]] = temp1.get(s[r],0) + 1
        #     while all(temp1.get(k,0) >= v for k,v in temp.items()):
        #         length = (r-l+1)
        #         if length < min_length:
        #             min_length = length
        #             sub = s[l:r+1]
        #         temp1[s[l]] -= 1
        #         l += 1
        # return sub

        if not t:
            return ""

        temp = Counter(t)
        required = len(t)
        l = 0
        start = 0
        min_length = float('inf')

        for r, ch in enumerate(s):
            if temp[ch] > 0:
                required -= 1

            temp[ch] -= 1

            while required == 0:
                length = r - l + 1

                if length < min_length:
                    min_length = length
                    start = l

                temp[s[l]] += 1

                if temp[s[l]] > 0:
                    required += 1

                l += 1

        return "" if min_length == float('inf') else s[start:start + min_length]
                

        