class Solution:
    def reverse(self, x: int) -> int:
        # sign = 1
        # if x < 0:
        #     x = -x
        #     sign = -1
        # temp = int("".join(reversed(str(x)))) * sign
        # if -2**31 <= temp <= 2**31-1:
        #     return temp
        # return 0
        # temp = 0
        # while x > 0:
        #     digit = x % 10
        #     temp = temp * 10 + digit
        #     x = x // 10
        # return temp
        negative = x < 0
        x = -x if x > 0 else x
        temp = 0

        limit = -2147483648 if negative else -2147483647

        while x != 0:
            digit = x % -10
            x = (x - digit) // 10

            if temp < -214748364:
                return 0
            if temp == -214748364 and digit < limit % -10:
                return 0

            temp = temp * 10 + digit

        return temp if negative else -temp


        