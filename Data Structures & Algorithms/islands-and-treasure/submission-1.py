class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        lr, lc = len(grid), len(grid[0])
        queue = deque([])
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        for i in range(lr):
            for j in range(lc):
                if grid[i][j] == 0:
                    queue.append((i,j))
        distance = 0
        while queue:
            distance += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    if nr < 0 or nc < 0 or nr >= lr or nc >= lc or grid[nr][nc] == -1:
                        continue
                    if grid[nr][nc] == 2147483647:
                        queue.append((nr,nc))
                        grid[nr][nc] = distance


