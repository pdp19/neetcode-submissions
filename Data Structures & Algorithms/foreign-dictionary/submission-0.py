class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjList = defaultdict(list)
        for i in range(1, len(words)):
            a = words[i-1]
            b = words[i]
            if len(b) < len(a) and a.startswith(b):
                return ""
            for j in range(min(len(b), len(a))):
                if a[j] == b[j]:
                    continue
                else:
                    adjList[a[j]].append(b[j])
                    break
        res = []
        indegree = {ch:0 for word in words for ch in word}
        for key,value in adjList.items():
            for val in value:
                indegree[val] += 1
        queue = deque([key for key in indegree if indegree[key]==0])
        while queue:
            curr = queue.popleft()
            res.append(curr)
            for node in adjList[curr]:
                indegree[node] -= 1
                if indegree[node] == 0:
                    queue.append(node)
        # return "".join(res) if all(indegree[key] == 0 for key in indegree.keys()) else ""
        return "".join(res) if len(res) == len(indegree) else ""