class Solution:
    def addBinary(self, a: str, b: str) -> str:
        # return bin(int(a, 2) + int(b, 2))[2:]
        carry = 0
        res = []
        i, j = len(a) - 1, len(b) - 1
        while i >= 0 or j >= 0 or carry:
            x = int(a[i]) if i >= 0 else 0
            y = int(b[j]) if j >= 0 else 0
            total = x + y + carry
            digit = total % 2
            carry = total // 2
            res.append(str(digit))
            i -= 1
            j -= 1
        return "".join(reversed(res))