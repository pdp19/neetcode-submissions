class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = defaultdict(list)
        for i, j, t in times:
            adjList[i].append((t, j))
        heap = [(0, k)]
        visited = set()
        total = 0
        while heap:
            time, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            total = max(total, time)
            for ti, nei in adjList[node]:
                if nei in visited:
                    continue
                heapq.heappush(heap, (total+ti, nei))
        return total if len(visited) == n else -1