class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return n
        l, r = 0, 1
        temp = set(s[0])
        max_length = 1
        while r < n:
            if s[r] not in temp:
                temp.add(s[r])
                max_length = max(max_length, (r-l+1))
                r += 1
            else:
                while s[r] in temp:
                    temp.remove(s[l])
                    l += 1
        return max_length