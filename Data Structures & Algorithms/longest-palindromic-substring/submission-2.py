class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        res = ""
        max_length = 0
        for i in range(n):
            # l, r = i-1, i+1
            l = r = i
            while l >= 0 and r <= n-1:
                if s[l] == s[r]:
                    length = (r-l+1)
                    if length > max_length:
                        res = s[l:r+1]
                        max_length = length
                    l -= 1
                    r += 1
                else:
                    break
            l, r = i, i+1
            while l >= 0 and r <= n-1:
                if s[r] == s[l]:
                    length = (r-l+1)
                    if length > max_length:
                        res = s[l:r+1]
                        max_length = length
                    l -= 1
                    r += 1
                else:
                    break
        return res