class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row, col = len(grid), len(grid[0])
        count = 0
        def dfs(r, c):
            grid[r][c]="0"
            neighbours = (-1, 0), (1, 0), (0, -1), (0, 1)
            for dy, dx in neighbours:
                ny, nx = r+dy, c+dx
                if 0<=ny<row and 0<=nx<col:
                    if grid[ny][nx]=="1":
                        dfs(ny, nx)
        for r in range(row):
            for c in range(col):
                if grid[r][c]=="1":
                    count+=1
                    dfs(r, c)
        return count