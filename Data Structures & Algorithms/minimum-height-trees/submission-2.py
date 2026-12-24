class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        # adjList = defaultdict(list)
        # for i,j in edges:
        #     adjList[i].append(j)
        #     adjList[j].append(i)
        # visited = set()
        # def dfs(node, count):
        #     max_count = count
        #     visited.add(node)
        #     for curr in adjList[node]:
        #         if curr not in visited:
        #             # count = max(count, 1+dfs(curr, 0)) - this works without max count and then return count directly 
        #             max_count = max(max_count, dfs(curr, count+1))
        #     return max_count
        # res = []
        # for i in range(n):
        #     h = dfs(i, 0)
        #     res.append(h)
        #     visited.clear()
        # min_ = min(res)
        # return [i for i in range(n) if res[i] == min_]

        # BFS 
        if n <= 2:
            return list(range(n))
        adjList = defaultdict(list)
        degree = [0] * n
        for i,j in edges:
            adjList[i].append(j)
            adjList[j].append(i)
            degree[i] += 1
            degree[j] += 1
        queue = deque([i for i in range(n) if degree[i] == 1])
        count = n
        while count > 2:
            count -= len(queue)
            for _ in range(len(queue)):
                curr = queue.popleft()
                for node in adjList[curr]:
                    degree[node] -= 1
                    if degree[node] == 1:
                        queue.append(node)
        return list(queue)