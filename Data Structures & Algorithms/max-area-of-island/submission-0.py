class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        maxarea = 0
        def dfs(r, c):
            area = 1
            for dy, dx in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = dy+r, dx+c
                if 0<=nr<row and 0<=nc<col and grid[nr][nc] == 1:
                    grid[nr][nc]=0
                    area += dfs(nr, nc)
            return area
        for r in range(row):
            for c in range(col):
                if grid[r][c]==1:
                    grid[r][c] = 0
                    area = dfs(r, c)
                    maxarea = max(maxarea, area)
        return maxarea