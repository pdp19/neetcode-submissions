class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = defaultdict(list)
        for i,j in edges:
            adjList[i].append(j)
            adjList[j].append(i)
        visited = set()
        count = 0
        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for neigh in adjList[node]:
                dfs(neigh)
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        return count