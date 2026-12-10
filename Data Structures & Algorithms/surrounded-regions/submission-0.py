class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row, col = len(board), len(board[0])
        def dfs(r, c):
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = dr+r, dc+c
                if 0<=nr<row and 0<=nc<col and board[nr][nc]=='O':
                    board[nr][nc]='#'
                    dfs(nr, nc)
        for r in range(row):
            if board[r][0]=='O':
                board[r][0]='#'
                dfs(r, 0)
            if board[r][col-1]=='O':
                board[r][col-1]='#'
                dfs(r, col-1)
        for c in range(col):
            if board[0][c]=='O':
                board[0][c]='#'
                dfs(0, c)
            if board[row-1][c]=='O':
                board[row-1][c]='#'
                dfs(row-1, c)
        for r in range(row):
            for c in range(col):
                if board[r][c]=='O':
                    board[r][c]='X'
                elif board[r][c]=='#':
                    board[r][c]='O'
        return 