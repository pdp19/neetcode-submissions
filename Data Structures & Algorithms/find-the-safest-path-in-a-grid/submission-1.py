class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        lr, lc = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        if grid[lr-1][lc-1] == 1:
            return 0
        visited = set()
        queue = deque([])
        for i in range(lr):
            for j in range(lc):
                if grid[i][j] == 1:
                    visited.add((i,j))
                    queue.append((i,j))
        dist = [[0]*lc for _ in range(lr)]
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    if nr < 0 or nc < 0 or nr >= lr or nc >= lc or (nr,nc) in visited:
                        continue
                    new_dist = dist[r][c] + abs(r-nr) + abs(c-nc)
                    dist[nr][nc] = new_dist
                    queue.append((nr,nc))
                    visited.add((nr,nc))
        heap = [(-dist[0][0], 0,0)]
        visited = {(0,0)}
        while heap:
            cost, r,c = heapq.heappop(heap)
            if r == lr-1 and c == lc-1:
                return -cost
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if nr < 0 or nc < 0 or nr >= lr or nc >= lc or (nr,nc) in visited:
                    continue
                new_cost = min(-cost, dist[nr][nc])
                heapq.heappush(heap, (-new_cost, nr,nc))
                visited.add((nr,nc))
        return -1