class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def check9(arr):
            a = [i for i in arr if i != "."]
            return len(a) == len(set(a))
        if not all(check9(board[row]) for row in range(9)):
            return False
        if not all(check9([board[row][col] for row in range(9)]) for col in range(9)):
            return False
        neighbours = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 0), (0, 1),
            (1, -1), (1, 0), (1, 1),
        ]
        for rcentre in [1,4,7]:
            for ccentre in [1,4,7]:
                arr = []
                for dy, dx in neighbours:
                    ny, nx = rcentre+dy, ccentre+dx
                    arr.append(board[ny][nx])
                if not check9(arr):
                    return False
        return True

