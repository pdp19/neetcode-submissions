class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lr, lc = len(matrix), len(matrix[0])
        start_row = 0
        end_row = lr-1
        while start_row <= end_row:
            mid_row = (start_row+end_row)//2
            if target < matrix[mid_row][0]:
                end_row = mid_row - 1
            elif target > matrix[mid_row][-1]:
                start_row = mid_row + 1
            else:
                start_col = 0
                end_col = lc - 1
                while start_col <= end_col:
                    mid_col = (start_col + end_col) // 2
                    if matrix[mid_row][mid_col] == target:
                        return True
                    elif matrix[mid_row][mid_col] > target:
                        end_col = mid_col - 1
                    else:
                        start_col = mid_col + 1
                return False
        return False

