class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."]*n for _ in range(n)]
        result = []
        def workable(row, col):
            for c in range(n):
                if board[row][c] == "Q":
                    return False
            for r in range(n):
                if board[r][col] == "Q":
                    return False
            for r, c in [
                (row - 1, col - 1),
                (row - 1, col + 1),
                (row + 1, col - 1),
                (row + 1, col + 1)
            ]:
                while 0 <= r < n and 0 <= c < n:
                    if board[r][c] == "Q":
                        return False
                    r += 1 if r > row else -1
                    c += 1 if c > col else -1
            return True
        def backtrack(col):
            if col==n:
                result.append(["".join(row) for row in board])
                return
            for row in range(n):
                if workable(row, col):
                    board[row][col]="Q"
                    backtrack(col+1)
                    board[row][col]="."
        backtrack(0)
        return result