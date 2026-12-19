class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adjList = defaultdict(list)
        n = len(edges)
        for i, j in edges:
            adjList[i].append(j)
            adjList[j].append(i)
        visited = set()
        # def isCycle(node, parent):
        #     visited.add(node)
        #     for neigh in adjList[node]:
        #         if neigh == parent:
        #             continue 
        #         if neigh in visited:
        #             return True
        #         if isCycle(neigh, node):
        #             return True
        #     return False
        # for i,j in reversed(edges):
        #     adjList[j].remove(i)
        #     adjList[i].remove(j)
        #     visited.clear()
        #     if not isCycle(1, None) and len(visited) == n:
        #         return [i,j]
        #     adjList[j].append(i)
        #     adjList[i].append(j)

        parent = list(range(n+1))
        size = [1] * (n+1)
        # component = n+1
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
            if size[px] < size[py]:
                px, py = py, px
            parent[py] = px
            size[px] += size[py]
            # component -= 1
            return True
        for i, j in edges:
            if not union(i,j):
                return [i,j]
        
            