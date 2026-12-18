class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjList = defaultdict(list)
        for i,j, cost in flights:
            adjList[i].append((j,cost))
        # cost = {node: float('inf') for node in range(n)}
        cost = defaultdict(lambda: float('inf'))
        # cost[src] = 0
        cost[(src, 0)] = 0
        print(cost)
        heap = [(0, src, 0)]
        while heap:
            curr_cost, curr_node, stops = heapq.heappop(heap)
            if curr_cost > cost[(curr_node, stops)]:
                continue
            if curr_node == dst:
                return curr_cost
            if stops == k+1:
                continue
            for de,co in adjList[curr_node]:
                new_cost = curr_cost + co
                if new_cost < cost[(de, stops+1)]:
                    cost[(de, stops+1)] = new_cost
                    heapq.heappush(heap, (new_cost, de, stops+1))
        return -1