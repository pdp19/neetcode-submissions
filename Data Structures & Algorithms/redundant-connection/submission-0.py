class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adjList = defaultdict(list)
        n = len(edges)
        for i, j in edges:
            adjList[i].append(j)
            adjList[j].append(i)
        visited = set()
        def isCycle(node, parent):
            visited.add(node)
            for neigh in adjList[node]:
                if neigh == parent:
                    continue 
                if neigh in visited:
                    return True
                if isCycle(neigh, node):
                    return True
            return False
        for i,j in reversed(edges):
            adjList[j].remove(i)
            adjList[i].remove(j)
            visited.clear()
            if not isCycle(1, None) and len(visited) == n:
                return [i,j]
            adjList[j].append(i)
            adjList[i].append(j)