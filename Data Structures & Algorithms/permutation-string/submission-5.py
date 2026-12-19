class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s2)
        m = len(s1)
        if m > n:
            return False
        for i in range(n-m+1):
            temp = s2[i:i+m]
            if Counter(s1) == Counter(temp):
                return True
        return False