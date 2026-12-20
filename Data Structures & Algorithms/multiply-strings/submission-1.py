class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        n1 = len(num1)
        n2 = len(num2)
        res = [0] * (n1+n2)
        for i in range(n1):
            for j in range(n2):
                temp = int(num1[i]) * int(num2[j])
                digit = temp%10
                carry = temp//10
                res[i+j+1] += digit
                res[i+j] += carry
        for i in range(len(res)-1, 0, -1):
            res[i-1] += res[i] // 10
            res[i] %= 10
        return "".join(map(str,res)).lstrip('0') or '0'

