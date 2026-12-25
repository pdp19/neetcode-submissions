class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s)
        l,r = 0, n-1
        k = 0
        while l <= r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                k += 1
                # if k > 1:
                #     return False
                # if s[l+1] == s[r]:
                #     l += 1
                # elif s[l] == s[r-1]:
                #     r -= 1
                # else:
                #     return False
                if k == 1:
                    left, right = l, r
                    l += 1
                elif k == 2:
                    l, r = left, right-1
                else:
                    return False
        return True
