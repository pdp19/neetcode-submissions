class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        res = []
        adjList = defaultdict(list)
        for (A, B), val in zip(equations, values):
            adjList[A].append((val, B))
            adjList[B].append((1/val,A))
        visited = set()
        def dfs(i,j, total):
            if i not in adjList or j not in adjList:
                return -1.0
            if i == j:
                return total
            for node in adjList[i]:
                if node[1] not in visited:
                    visited.add(node[1])
                    out = dfs(node[1], j, total*node[0])
                    if out != -1.0:
                        return out
            return -1.0
        for i,j in queries:
            out = dfs(i, j, 1)
            res.append(out)
            visited.clear()
        return res