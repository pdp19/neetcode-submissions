class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        indegree = [0]*n
        adjList = defaultdict(list)
        for i,j in prerequisites:
            indegree[i] += 1
            adjList[j].append(i)
        queue = deque([i for i in range(n) if indegree[i]==0])
        while queue:
            curr = queue.popleft()
            for pre in adjList[curr]:
                indegree[pre] -= 1
                if indegree[pre] == 0:
                    queue.append(pre)
        return all(val == 0 for val in indegree)


        