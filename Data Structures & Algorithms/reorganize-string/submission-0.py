class Solution:
    def reorganizeString(self, s: str) -> str:
        n = len(s)
        res = [""] * n
        temp = Counter(s).most_common()
        i = 0
        for k,v in temp:
            if v > (n+1)//2:
                return ""
            while v:
                if i >= n:
                    i = 1
                res[i] = k
                i += 2
                v -= 1
        return "".join(res)