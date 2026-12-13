class Solution:
    def reverseBits(self, n: int) -> int:
        # return int(format(n, "032b")[::-1], 2)
        # res = 0
        # for i in range(32):
        #     res = (res << 1) | (n&1)
        #     n >>= 1
        # return res
        res = 0
        for i in range(32):
            last_bit = n % 2
            res = res * 2
            res = res + last_bit
            n = n // 2
        return res