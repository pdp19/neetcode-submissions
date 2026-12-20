class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        lr, lc = len(grid), len(grid[0])
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        visited = set()
        max_area = 0
        def dfs(r,c):
            if r < 0 or c < 0 or r >= lr or c >= lc or (r,c) in visited:
                return 0
            count = 1
            visited.add((r,c))
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if nr < 0 or nc < 0 or nr >= lr or nc >= lc or (nr,nc) in visited:
                    continue
                if grid[nr][nc] == 1:
                    count += dfs(nr,nc)
            return count

        for i in range(lr):
            for j in range(lc):
                if (i,j) not in visited and grid[i][j] == 1:
                    area = dfs(i,j)
                    max_area = max(area, max_area)
        return max_area