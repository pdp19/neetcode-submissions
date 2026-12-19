class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()
        while n != 1:
            if n in visited:
                return False
            visited.add(n)
            temp = 0
            while n > 0:
                digit = n % 10
                n = n // 10
                temp += digit * digit
            n = temp
        return True