class Solution:
    def myPow(self, x: float, n: int) -> float:
        total = 1
        if n < 0:
            x = 1 / x
            n = -n
        while n > 0:
            if n % 2 == 1:
                total *= x
            x *= x
            n = n//2
        return total
        