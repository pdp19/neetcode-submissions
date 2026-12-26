class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # lr, lc = len(grid), len(grid[0])
        # directions = [(1,0), (0,1)]
        # heap = [(grid[0][0], 0,0)]
        # visited = set()
        # while heap:
        #     cost, r, c = heapq.heappop(heap)
        #     if (r,c) in visited:
        #         continue
        #     visited.add((r,c))
        #     if r == lr - 1 and c == lc - 1:
        #         return cost
        #     for dr, dc in directions:
        #         nr, nc = r+dr, c+dc
        #         if nr<0 or nc<0 or nr>=lr or nc>=lc or (nr,nc) in visited:
        #             continue
        #         heapq.heappush(heap, (cost+grid[nr][nc], nr, nc))
        # return cost

        # DP
        lr, lc = len(grid), len(grid[0])
        dp = [[0]*(lc) for _ in range(lr)]
        dp[0][0] = grid[0][0]
        for i in range(1, lr):
            dp[i][0] = dp[i-1][0] + grid[i][0]
        for i in range(1, lc):
            dp[0][i] = dp[0][i-1] + grid[0][i]
        for i in range(1, lr):
            for j in range(1, lc):
                dp[i][j] = min((dp[i-1][j] + grid[i][j]), (dp[i][j-1] + grid[i][j]))
        return dp[lr-1][lc-1]

        