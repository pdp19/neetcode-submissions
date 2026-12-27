class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        parent = list(range(n))
        size = [1] * n
        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(x,y):
            px = find(x)
            py = find(y)
            if px == py:
                return False
            if size[px] < size[py]:
                py, px = px, py
            parent[py] = px
            size[px] += size[py]
            return True
        
        original = edges[:]
        edges.sort(key=lambda x:x[2])
        allCost = 0
        for i, j, weight in edges:
            if union(i,j):
                allCost += weight

        def calCost(a, b):
            nonlocal parent, size
            parent = list(range(n))
            size = [1] * n
            cost = 0
            count = 0
            if b:
                i, j, weight = original[a]
                union(i, j)
                cost += weight
                count += 1
            for i, j, weight in edges:
                if [i, j, weight] != original[a]:
                    if union(i, j):
                        cost += weight
                        count += 1
            return cost if count == n-1 else float('inf')
        critical = []
        pseudo = []
        for idx in range(len(original)):
            if calCost(idx, False) > allCost:
                critical.append(idx)
            elif calCost(idx, True) == allCost:
                pseudo.append(idx)
        return [critical, pseudo]