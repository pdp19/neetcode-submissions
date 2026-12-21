class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # lr, lc = len(matrix), len(matrix[0])
        # directions = [(1,0), (-1,0), (0,1), (0,-1)]
        # count = 0
        # def dfs(r,c):
        #     count = 1
        #     if r <0 or c<0 or r>=lr or c>=lc:
        #         return 0
        #     for dr, dc in directions:
        #         nr, nc = r+dr, c+dc
        #         if nr <0 or nc<0 or nr>=lr or nc>=lc:
        #             continue
        #         if matrix[r][c] >= matrix[nr][nc]:
        #             continue
        #         count = max(count, 1 + dfs(nr,nc))
        #     return count
        # max_count = 0      
        # for i in range(lr):
        #     for j in range(lc):
        #         count = dfs(i,j)
        #         max_count = max(count, max_count)
        # return max_count

        # DP
        lr, lc = len(matrix), len(matrix[0])
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        dp = [[0] * lc for _ in range(lr)]

        def dfs(r, c):
            if dp[r][c] != 0:
                return dp[r][c]

            count = 1

            for dr, dc in directions:
                nr, nc = r+dr, c+dc

                if nr < 0 or nc < 0 or nr >= lr or nc >= lc:
                    continue

                if matrix[r][c] >= matrix[nr][nc]:
                    continue

                count = max(count, 1 + dfs(nr,nc))

            dp[r][c] = count
            return count

        max_count = 0

        for i in range(lr):
            for j in range(lc):
                count = dfs(i,j)
                max_count = max(count, max_count)

        return max_count
        