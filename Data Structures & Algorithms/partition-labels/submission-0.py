class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        temp = defaultdict()
        for i,ch in enumerate(s):
            temp[ch] = i
        res = []
        part = 0
        n = len(s)
        i = 0
        start = 0
        while i < n:
            part = max(temp[s[i]], part)
            if i == part:
                res.append(part-start+1)
                start = part + 1
            i += 1
        return res