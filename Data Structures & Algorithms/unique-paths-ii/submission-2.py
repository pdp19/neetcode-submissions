class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        # lr, lc = len(obstacleGrid), len(obstacleGrid[0])
        # directions = [(1,0),(0,1)]
        # count = 0
        # def backtrack(r,c):
        #     nonlocal count
        #     if obstacleGrid[r][c] == 1:
        #         return
        #     if r == lr-1 and c == lc-1:
        #         count += 1
        #         return
        #     for dr, dc in directions:
        #         nr, nc = r+dr, c+dc
        #         if nr < 0 or nc < 0 or nr >= lr or nc >= lc:
        #             continue
        #         if obstacleGrid[nr][nc] == 0:
        #             backtrack(nr,nc)
        # backtrack(0,0)
        # return count
        lr, lc = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0]*lc for _ in range(lr)]
        for i in range(lr):
            if obstacleGrid[i][0] == 0:
                dp[i][0] = 1
            else:
                dp[i][0] = 0
                break
        for i in range(lc):
            if obstacleGrid[0][i] == 0:
                dp[0][i] = 1
            else:
                dp[0][i] = 0
                break
        for i in range(1, lr):
            for j in range(1, lc):
                if obstacleGrid[i][j] == 0:
                    dp[i][j] = dp[i-1][j] + dp[i][j-1] 
        return dp[lr-1][lc-1]