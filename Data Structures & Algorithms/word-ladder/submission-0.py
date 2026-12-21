class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adjList = defaultdict(list)
        def isNeighbor(w1, w2):
            count = 0
            for a, b in zip(w1, w2):
                if a != b:
                    count += 1
                if count > 1:
                    return False
            return count == 1
        if beginWord not in wordList:
            wordList = [beginWord] + wordList
        n = len(wordList)
        for i in range(n):
            for j in range(i+1, n):
                if isNeighbor(wordList[i], wordList[j]):
                    adjList[wordList[i]].append(wordList[j])
                    adjList[wordList[j]].append(wordList[i])
        queue = deque([(1, beginWord)])
        visited = {beginWord}
        while queue:
            count, curr = queue.popleft()
            if curr == endWord:
                return count
            for node in adjList[curr]:
                if node not in visited:
                    visited.add(curr)
                    queue.append((count+1,node))
        return 0