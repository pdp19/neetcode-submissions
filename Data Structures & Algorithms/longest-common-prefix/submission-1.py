class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        w1 = strs[0]
        for i in range(len(w1)):
            ch = w1[i]
            for s in strs[1:]:
                if i >= len(s) or ch != s[i]:
                    return w1[:i]
        return w1