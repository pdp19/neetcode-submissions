class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        len_row, len_col = len(grid), len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        visited = set()
        count = 0
        def dfs(r,c):
            closed = True
            visited.add((r,c))
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (nr < 0 or nc < 0 or nr >= len_row or nc >= len_col):
                    closed = False
                    continue
                if (nr,nc) not in visited and grid[nr][nc] == 0:
                    if not dfs(nr, nc):
                        closed = False
            return closed
        for i in range(len_row):
            for j in range(len_col):
                if (i,j) not in visited and grid[i][j] == 0:
                    if dfs(i,j):
                        count += 1
                visited.add((i,j))
        return count