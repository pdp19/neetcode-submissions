class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        lr, lc = len(matrix), len(matrix[0])
        k = lr
        for i in range(lr//2):
            for j in range(i, lc-1-i):
                first = matrix[i][j]
                second = matrix[j][lc-1-i]
                third = matrix[lr-1-i][lc-1-j]
                forth = matrix[lr-1-j][i]
                matrix[i][j] = forth
                matrix[j][lc-1-i] = first
                matrix[lr-1-i][lc-1-j] = second
                matrix[lr-1-j][i] = third

        