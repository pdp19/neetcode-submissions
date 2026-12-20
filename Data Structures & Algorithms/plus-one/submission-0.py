class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # carry = 0
        # n = len(digits)
        # res = []
        # for i in range(n-1,-1,-1):
        #     if i == n-1:
        #         temp = digits[i] + 1
        #     else:
        #         temp = digits[i] + carry
        #     digit = temp%10
        #     carry = temp//10
        #     res.append(digit)
        # if carry:
        #     res.append(carry)
        # return list(reversed(res))

        for i in range(len(digits)-1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        digits.insert(0, 1)
        return digits

        