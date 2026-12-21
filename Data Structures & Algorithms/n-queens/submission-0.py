class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        grid = [["."]*n for _ in range(n)]
        print(grid)
        res = []
        cols = set()
        pos_dig = set()
        neg_dig = set()
        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in grid])
                return
            for c in range(n):
                if c in cols or r+c in pos_dig or r-c in neg_dig:
                    continue
                grid[r][c] = 'Q'
                cols.add(c)
                pos_dig.add(r+c)
                neg_dig.add(r-c)
                backtrack(r+1)
                grid[r][c] = '.'
                cols.remove(c)
                pos_dig.remove(r+c)
                neg_dig.remove(r-c)
        backtrack(0)
        return res
