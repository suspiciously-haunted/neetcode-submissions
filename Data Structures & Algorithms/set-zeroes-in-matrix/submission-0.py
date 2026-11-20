class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        row, col = len(matrix), len(matrix[0])
        row_zero, col_zero = set(), set()
        for r in range(row):
            for c in range(col):
                if matrix[r][c]==0:
                    row_zero.add(r)
                    col_zero.add(c)
        for r in row_zero:
            for c in range(col):
                matrix[r][c] = 0
        for c in col_zero:
            for r in range(row):
                matrix[r][c] = 0
        return
