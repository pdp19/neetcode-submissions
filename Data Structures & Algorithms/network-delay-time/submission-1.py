class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Bellman ford:
        cost = [float('inf')] * (n+1)
        cost[k] = 0
        for i in range(n-1):
            for u,v, co in times:
                cost[v] = min(cost[u]+co, cost[v])
        res = max(cost[1:])
        return res if res != float('inf') else -1
        # Dijsktra 
        # adjList = defaultdict(list)
        # for i, j, t in times:
        #     adjList[i].append((t, j))
        # timeCosts = {node: float('inf') for node in range(1, n+1)}
        # timeCosts[k] = 0
        # heap = [(0, k)]
        # visited = set()
        # total = 0
        # while heap:
        #     time, node = heapq.heappop(heap)
        #     if time > timeCosts[node]:
        #         continue
        #     visited.add(node)
        #     for ti, nei in adjList[node]:
        #         if nei in visited:
        #             continue
        #         new_time = time + ti
        #         if new_time < timeCosts[nei]:
        #             timeCosts[nei] = new_time
        #             heapq.heappush(heap, (new_time, nei))
        # return max(timeCosts.values()) if len(visited) == n else -1
        
        # Normal Dijkstra with heap
        # adjList = defaultdict(list)
        # for i, j, t in times:
        #     adjList[i].append((t, j))
        # heap = [(0, k)]
        # visited = set()
        # total = 0
        # while heap:
        #     time, node = heapq.heappop(heap)
        #     if node in visited:
        #         continue
        #     visited.add(node)
        #     total = max(total, time)
        #     for ti, nei in adjList[node]:
        #         if nei in visited:
        #             continue
        #         heapq.heappush(heap, (total+ti, nei))
        # return total if len(visited) == n else -1