class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row, col = len(board), len(board[0])
        def dfs(r, c, i):
            seen.add((r, c))
            if i==len(word):
                return True
            for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ny, nx = dy+r, dx+c
                if (0 <= ny < row and 0 <= nx < col) and (ny, nx) not in seen and board[ny][nx]==word[i]:
                    if dfs(ny, nx, i+1):
                        return True
            seen.remove((r, c))
            return False
                
        for r in range(row):
            for c in range(col):
                if board[r][c]==word[0]:
                    seen = set()
                    if dfs(r, c, 1):
                        return True
        return False
        