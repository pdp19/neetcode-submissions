class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        n = columnNumber
        while n > 0:
            n -= 1
            remain = n%26
            n = n//26
            ch = chr(remain + ord('A'))
            res.append(ch)
        return "".join(reversed(res))
