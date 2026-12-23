class Solution:
    def romanToInt(self, s: str) -> int:
        mapping = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        n = len(s)
        res = mapping[s[0]]
        for i in range(1, n):
            if s[i] == "I":
                res += 1
            elif s[i] == "V":
                if s[i-1] == "I":
                    res += 4-1
                else:
                    res += 5
            elif s[i] == "X":
                if s[i-1] == "I":
                    res += 9-1
                else:
                    res += 10
            elif s[i] == "L":
                if s[i-1] == "X":
                    res += 40-10
                else:
                    res += 50
            elif s[i] == "C":
                if s[i-1] == "X":
                    res += 90-10
                else:
                    res += 100
            elif s[i] == "D":
                if s[i-1] == "C":
                    res += 400-100
                else:
                    res += 500
            elif s[i] == "M":
                if s[i-1] == "C":
                    res += 900-100
                else:
                    res += 1000
        return res
        