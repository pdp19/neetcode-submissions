class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        lr, lc = len(matrix), len(matrix[0])
        first_row = any(matrix[0][i]==0 for i in range(lc))
        first_col = any(matrix[i][0]==0 for i in range(lr))
        for i in range(1, lr):
            for j in range(1, lc):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        for i in range(1, lr):
            for j in range(1, lc):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        if first_row:
            for j in range(lc):
                matrix[0][j] = 0
        if first_col:
            for i in range(lr):
                matrix[i][0] = 0
        
        