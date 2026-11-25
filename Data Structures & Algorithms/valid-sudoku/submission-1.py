class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            rows = [board[row][c] for c in range(9) if board[row][c] != "."]
            if len(set(rows)) != len(rows):
                return False
        for col in range(9):
            cols = [board[r][col] for r in range(9) if board[r][col]!="."]
            if len(set(cols)) != len(cols):
                return False
        for rcentre in range(1, 10, 3):
            for ccentre in range(1, 10, 3):
                square = set()
                for dy in range(-1, 2):
                    for dx in range(-1, 2):
                        ny, nx = rcentre+dy, ccentre+dx
                        if board[ny][nx]!= ".":
                            if board[ny][nx] in square:
                                return False
                            square.add(board[ny][nx])
        return True