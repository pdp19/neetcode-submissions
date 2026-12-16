class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        lr, lc = len(grid), len(grid[0])
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        queue = deque([])
        min_time = 0
        # visited = set()
        fresh = 0
        for i in range(lr):
            for j in range(lc):
                if grid[i][j] == 2:
                    queue.append((i,j))
                    # visited.add((i,j))
                elif grid[i][j] == 1:
                    fresh += 1
        while queue and fresh > 0:
            for i in range(len(queue)):
                r,c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    if nr < 0 or nc < 0 or nr >= lr or nc >= lc:
                        continue
                    # if (nr,nc) not in visited and grid[nr][nc] == 1:
                    if grid[nr][nc] == 1:
                        queue.append((nr,nc))
                        # visited.add((nr,nc))
                        grid[nr][nc] = 2
                        fresh -= 1
            min_time += 1
        return min_time if fresh == 0 else -1