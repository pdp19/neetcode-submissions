class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        lr, lc = len(grid), len(grid[0])
        visited = set()
        count = 0
        directions = [(1,0), (-1,0), (0,1),(0,-1)]
        def dfs(i, j):
            if i < 0 or j < 0 or i >= lr or j >= lc or grid[i][j] == "0" or (i,j) in visited:
                return 
            visited.add((i,j))
            for r,c in directions:
                dfs(i+r, j+c)
            return
        for i in range(lr):
            for j in range(lc):
                if grid[i][j] == "1" and (i,j) not in visited:
                    # print(f"Found: {i} and {j}")
                    dfs(i,j)
                    count += 1
                visited.add((i,j))
        return count