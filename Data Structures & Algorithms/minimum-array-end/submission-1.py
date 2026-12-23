class Solution:
    def minEnd(self, n: int, x: int) -> int:
        # i = x
        # j = x
        # c = 1
        # while c < n:
        #     i += 1
        #     if (j & i) == x:
        #         c += 1
        #         j &= i
        # return i

        res = x
        remaining = n - 1
        bit = 1  # Tracks the current bit position in x (1, 2, 4, 8, ...)

        while remaining > 0:
            # If the current bit in x is 0, it's a free slot
            if (x & bit) == 0:
                # If the lowest bit of remaining is 1, turn this slot on in res
                if remaining & 1:
                    res |= bit
                # Move to the next bit of remaining
                remaining >>= 1
            
            # Shift to the next bit position in x
            bit <<= 1

        return res

