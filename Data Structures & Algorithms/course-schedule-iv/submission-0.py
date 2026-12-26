class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        n = numCourses
        adjList = defaultdict(list)
        indegree = [0]*n
        for i, j in prerequisites:
            adjList[i].append(j)
            # adjList[i].extend(adjList[j])
            indegree[j] += 1
        print(indegree)
        print(adjList)
        # res = []
        # for src, dst in queries:
        #     vals = adjList[src]
        #     if dst in vals:
        #         res.append(True)
        #     else:
        #         res.append(False)
        # return res

        visited = set()
        def dfs(src, dst):
            if src == dst:
                return True
            for node in adjList[src]:
                if node not in visited:
                    visited.add(node)
                    if dfs(node, dst):
                        return True
            return False
        res = []
        for src, dst in queries:
            out = dfs(src, dst)
            res.append(out)
            visited.clear()
        return res