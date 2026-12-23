class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1, l2 = len(word1), len(word2)
        res = []
        for i in range(min(l1,l2)):
            res.append(word1[i])
            res.append(word2[i])
            l1 -= 1
            l2 -= 1
        if l1:
            res.append(word1[len(word1)-l1:])
        if l2:
            res.append(word2[len(word2)-l2:])
        return "".join(res)