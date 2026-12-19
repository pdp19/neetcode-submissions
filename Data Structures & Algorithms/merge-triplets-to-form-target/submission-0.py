class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # n = len(triplets)
        # for i in range(n):
        #     for j in range(i+1, n):
        #         new = [max(triplets[i][0], triplets[j][0]), max(triplets[i][1], triplets[j][1]), max(triplets[i][2], triplets[j][2])]
        #         if new == target:
        #             return True
        # return False
        x = y = z = float("-inf")
        n = len(triplets)
        for a, b, c in triplets:
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            x = max(x, a)
            y = max(y, b)
            z = max(z, c)
        return [x,y,z] == target
            