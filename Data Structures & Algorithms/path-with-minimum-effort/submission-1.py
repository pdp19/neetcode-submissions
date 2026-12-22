class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        # Prim
        # lr, lc = len(heights), len(heights[0])
        # directions = [(1,0),(-1,0),(0,1),(0,-1)]
        # heap = [(0, 0,0)]
        # heapq.heapify(heap)
        # res = []
        # visited = set()
        # max_cost = 0
        # while heap:
        #     cost, r, c = heapq.heappop(heap)
        #     if (r,c) in visited:
        #         continue
        #     max_cost = max(cost, max_cost)
        #     if (r,c) == (lr-1,lc-1):
        #         return max_cost
        #     res.append(heights[r][c])
        #     visited.add((r,c))
        #     for dr, dc in directions:
        #         nr, nc = r+dr,c+dc
        #         if nr <0 or nc<0 or nr>=lr or nc>=lc:
        #             continue
        #         if (nr,nc) in visited:
        #             continue
        #         if (nr,nc) not in visited:
        #             heapq.heappush(heap, (abs(heights[r][c] - heights[nr][nc]), nr,nc))
        # return max_cost

        # Modified Dijstra
        lr, lc = len(heights), len(heights[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        heap = [(0, 0,0)]
        heapq.heapify(heap)
        res = []
        visited = set()
        while heap:
            cost, r, c = heapq.heappop(heap)
            if (r,c) in visited:
                continue
            if (r,c) == (lr-1,lc-1):
                return cost
            res.append(heights[r][c])
            visited.add((r,c))
            for dr, dc in directions:
                nr, nc = r+dr,c+dc
                if nr <0 or nc<0 or nr>=lr or nc>=lc:
                    continue
                if (nr,nc) in visited:
                    continue
                if (nr,nc) not in visited:
                    new_cost = max(cost, (abs(heights[r][c] - heights[nr][nc])))
                    heapq.heappush(heap, (new_cost, nr,nc))