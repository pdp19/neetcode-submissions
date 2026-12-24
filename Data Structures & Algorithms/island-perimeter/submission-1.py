class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # lr, lc = len(grid), len(grid[0])
        # directions = [(1,0),(0,1),(-1,0),(0,-1)]
        # count = 0
        # visited = set()
        # def dfs(r,c):
        #     nonlocal count
        #     if grid[r][c] == 0:
        #         return
        #     visited.add((r,c))
        #     for dr, dc in directions:
        #         nr, nc = r+dr, c+dc
        #         if (nr,nc) in visited:
        #             continue
        #         if nr < 0 or nc < 0 or nr >= lr or nc >= lc or grid[nr][nc] == 0:
        #             count += 1
        #             continue
        #         if grid[nr][nc] == 1:
        #             dfs(nr,nc)

        # for i in range(lr):
        #     for j in range(lc):
        #         if grid[i][j] == 1:
        #             dfs(i,j)
        #             break 
        #     else:
        #         continue
        #     break
        # return count

        #  non DFS
        count = 0
        lr, lc = len(grid), len(grid[0])
        for i in range(lr):
            for j in range(lc):
                if grid[i][j] == 1:
                    if i - 1 < 0 or grid[i - 1][j] == 0:
                        count += 1
                    if i + 1 >= lr or grid[i + 1][j] == 0:
                        count += 1
                    if j - 1 < 0 or grid[i][j - 1] == 0:
                        count += 1
                    if j + 1 >= lc or grid[i][j + 1] == 0:
                        count += 1
        return count
