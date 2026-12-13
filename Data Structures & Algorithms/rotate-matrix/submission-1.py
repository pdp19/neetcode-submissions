class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # lr, lc = len(matrix), len(matrix[0])
        # k = lr
        # for i in range(lr//2):
        #     for j in range(i, lc-1-i):
        #         first = matrix[i][j]
        #         second = matrix[j][lc-1-i]
        #         third = matrix[lr-1-i][lc-1-j]
        #         forth = matrix[lr-1-j][i]
        #         matrix[i][j] = forth
        #         matrix[j][lc-1-i] = first
        #         matrix[lr-1-i][lc-1-j] = second
        #         matrix[lr-1-j][i] = third
        # Transpose
        n = len(matrix)
        for i in range(n):
            for j in range(i, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
        

        