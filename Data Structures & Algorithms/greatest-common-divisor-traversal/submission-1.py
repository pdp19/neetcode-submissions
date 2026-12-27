class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        n = len(nums)
        parent = list(range(n))
        size = [1] * n
        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(x, y):
            px = find(x)
            py = find(y)
            if px == py:
                return False
            if size[py] < size[px]:
                px, py = py, px
            parent[px] = py
            size[py] += size[px] 
            return True

        # With GCD
        # for i in range(n):
        #     for j in range(i+1, n):
        #         if math.gcd(nums[i], nums[j]) > 1:
        #             union(i, j)
        # return all(find(i) == find(0) for i in range(n))

        # Without GCD
        factors = {}

        for i, num in enumerate(nums):
            factor = 2

            while factor * factor <= num:
                if num % factor == 0:
                    if factor in factors:
                        union(i, factors[factor])
                    else:
                        factors[factor] = i

                    while num % factor == 0:
                        num //= factor

                factor += 1

            if num > 1:
                if num in factors:
                    union(i, factors[num])
                else:
                    factors[num] = i

        return size[find(0)] == n
