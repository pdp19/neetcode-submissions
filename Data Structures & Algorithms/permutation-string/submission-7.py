class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s2)
        m = len(s1)
        if m > n:
            return False
        temp = s2[:m]
        c_s1 = Counter(s1)
        c_s2 = Counter(temp)
        if c_s1 == c_s2:
            return True
        for i in range(m,n):
            c_s2[s2[i-m]] -= 1
            c_s2[s2[i]] = c_s2.get(s2[i], 0) + 1
            if c_s1 == c_s2:
                return True
        return False



        # n = len(s2)
        # m = len(s1)
        # if m > n:
        #     return False
        # for i in range(n-m+1):
        #     temp = s2[i:i+m]
        #     if Counter(s1) == Counter(temp):
        #         return True
        # return False