class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = []
        for i in range(n):
            for j in range(i+1, n):
                x1, y1 = points[i]
                x2, y2 = points[j]
                cost = abs(x1-x2) + abs(y1-y2)
                edges.append((cost,i,j))
        edges.sort(key=lambda x: x[0])
        parent = list(range(n))
        # def find(x):
        #     while parent[x] != x:
        #         x = parent[x]
        #     return x
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        total = 0
        count = 0
        for cost, x, y in edges:
            px = find(x)
            py = find(y)
            if px != py:
                parent[py] = px
                total += cost
                count += 1
                if count == n-1:
                    break
        return total