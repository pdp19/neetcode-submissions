class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        n = len(asteroids)
        res = [asteroids[0]]
        for i in range(1, n):
            while asteroids[i] < 0 and res and res[-1] > 0:
                if abs(asteroids[i]) == abs(res[-1]):
                    res.pop()
                    break
                elif abs(asteroids[i]) > abs(res[-1]):
                    res.pop()
                else:
                    break
            else:
                res.append(asteroids[i])
        return res
