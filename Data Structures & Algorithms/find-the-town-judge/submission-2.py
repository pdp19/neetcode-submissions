class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # adjList = defaultdict(list)
        # indegree = [0] * (n+1)
        # for i,j in trust:
        #     adjList[i].append(j)
        #     indegree[j] += 1
        # for i in range(1, n+1):
        #     if indegree[i] == n-1 and not adjList[i]:
        #         return i
        # return -1
        
        indegree = [0] * (n + 1)
        for i, j in trust:
            indegree[i] -= 1
            indegree[j] += 1
        for i in range(1, n + 1):
            if indegree[i] == n - 1:
                return i
        return -1

        