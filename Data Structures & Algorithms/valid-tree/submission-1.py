class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjList = defaultdict(list)
        for i,j in edges:
            adjList[i].append(j)
            adjList[j].append(i)
        print(adjList)
        queue = deque([(0, None)])
        visited = set()
        while queue:
            node, parent = queue.popleft()
            visited.add(node)
            for neighbor in adjList[node]:
                if neighbor == parent:
                    continue
                if neighbor in visited:
                    return False
                queue.append((neighbor, node))
        return len(visited) == n

        # if len(edges) != n - 1:
        #     return False

        # adjList = defaultdict(list)

        # for i, j in edges:
        #     adjList[i].append(j)
        #     adjList[j].append(i)

        # visited = set()

        # def dfs(node):
        #     if node in visited:
        #         return

        #     visited.add(node)

        #     for neighbor in adjList[node]:
        #         dfs(neighbor)

        # dfs(0)

        # return len(visited) == n
        