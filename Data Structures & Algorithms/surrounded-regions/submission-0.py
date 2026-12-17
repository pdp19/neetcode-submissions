class Solution:
    def solve(self, board: List[List[str]]) -> None:
        lr, lc = len(board), len(board[0])
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(r, c):
            if r < 0 or c < 0 or r >= lr or c >= lc:
                return 
            if board[r][c] != "O":
                return
            board[r][c] = "T"
            for dr, dc in directions:
                dfs(r+dr, c+dc)
        for i in range(lr):
            for j in range(lc):
                if board[i][j] == "O" and (i == 0 or j == 0 or i == lr-1 or j == lc-1):
                    dfs(i, j)
        for i in range(lr):
            for j in range(lc):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "T":
                    board[i][j] = "O"