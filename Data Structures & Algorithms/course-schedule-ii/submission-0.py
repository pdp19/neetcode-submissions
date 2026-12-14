class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        adjList = defaultdict(list)
        indegree = [0] * n
        for i,j in prerequisites:
            adjList[j].append(i)
            indegree[i] += 1
        res = [i for i in range(n) if indegree[i]==0]
        queue = deque([i for i in range(n) if indegree[i]==0])
        while queue:
            curr = queue.popleft()
            for course in adjList[curr]:
                indegree[course] -= 1
                if indegree[course] == 0:
                    res.append(course)
                    queue.append(course)
        return res if all(val==0 for val in indegree) else []