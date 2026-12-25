class Solution:
    def totalNQueens(self, n: int) -> int:
        # res = [["."]*n for _ in range(n)]
        # col_set = set()
        # row_set = set()
        # dig_set = set()
        # dig_set2 = set()
        # count = 0
        # def backtrack(r,c):
        #     nonlocal count
        #     if len(row_set) == n:
        #         count += 1
        #         out.append(["".join(row) for row in res])
        #         return 
        #     if r < 0 or c < 0 or r >= n or c >= n:
        #         return
        #     for i in range(r, n):
        #         for j in range(c, n):
        #             if i not in row_set and j not in col_set and i+j not in dig_set and i-j not in dig_set2:
        #                 res[i][j] = "Q"
        #                 col_set.add(j)
        #                 row_set.add(i)
        #                 dig_set.add(i+j)
        #                 dig_set2.add(i-j)
        #                 backtrack(i+1, 0)
        #                 res[i][j] = "."
        #                 col_set.remove(j)
        #                 row_set.remove(i)
        #                 dig_set.remove(i+j)
        #                 dig_set2.remove(i-j)
        # backtrack(0,0)
        # return count

        # optimal
        res = [["."]*n for _ in range(n)]
        col_set = set()
        dig_set = set()
        dig_set2 = set()
        count = 0
        def backtrack(r):
            nonlocal count
            if r == n:
                count += 1
                return 
            for c in range(n):
                if c not in col_set and r+c not in dig_set and r-c not in dig_set2:
                    res[r][c] = "Q"
                    col_set.add(c)
                    dig_set.add(r+c)
                    dig_set2.add(r-c)
                    backtrack(r+1)
                    res[r][c] = "."
                    col_set.remove(c)
                    dig_set.remove(r+c)
                    dig_set2.remove(r-c)
        backtrack(0)
        return count