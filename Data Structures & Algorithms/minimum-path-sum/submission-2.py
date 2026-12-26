class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        lr, lc = len(grid), len(grid[0])
        # directions = [(1,0), (-1,0), (0,1), (0,-1)]
        directions = [(1,0), (0,1)]
        heap = [(grid[0][0], 0,0)]
        visited = set()
        while heap:
            cost, r, c = heapq.heappop(heap)
            if (r,c) in visited:
                continue
            visited.add((r,c))
            if r == lr - 1 and c == lc - 1:
                return cost
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if nr<0 or nc<0 or nr>=lr or nc>=lc or (nr,nc) in visited:
                    continue
                heapq.heappush(heap, (cost+grid[nr][nc], nr, nc))
        return cost