class Solution:
    def getSum(self, a: int, b: int) -> int:
        # while b:
        #     a, b = a ^ b, (a & b) << 1
        # return a
        mask = 0xFFFFFFFF
        while b:
            a, b = (a ^ b) & mask, ((a & b) << 1) & mask
        return a if a <= 0x7FFFFFFF else ~(a ^ mask)
        