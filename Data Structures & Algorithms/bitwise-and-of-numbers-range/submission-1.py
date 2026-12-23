class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        
        # res = left
        # for i in range(left, right+1):
        #     res &= i
        # return res

        count = 0
        while left < right:
            left >>= 1
            right >>= 1
            count += 1
        return left << count