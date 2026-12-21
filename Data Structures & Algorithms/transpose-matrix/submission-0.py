class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        lr, lc = len(matrix), len(matrix[0])
        res = [[0]*lr for _ in range(lc)]
        for i in range(lr):
            for j in range(lc):
                res[j][i] = matrix[i][j]
        return res