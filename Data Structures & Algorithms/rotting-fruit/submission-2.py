class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        queue = deque()
        time = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==2:
                    queue.append((r, c))
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                nr, nc = r+dr, c+dc
                if 0<=nr<row and 0<=nc<col and grid[nr][nc]==1:
                    grid[nr][nc]=grid[r][c]+1
                    queue.append((nr, nc))
                    time = max(time, grid[nr][nc]-2)
        for r in range(row):
            for c in range(col):
                if grid[r][c]==1:
                    return -1
        return time