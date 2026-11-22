class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row, col = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        def dfs(r, c, location):
            if (r, c) in location:
                return
            location.add((r, c))
            for dy, dx in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                ny, nx = dy+r, dx+c
                if 0<=ny<row and 0<=nx<col:
                    if heights[ny][nx]>=heights[r][c]:
                        dfs(ny, nx, location)
        for r in range(row):
            dfs(r, 0, pacific)
            dfs(r, col - 1, atlantic)

        for c in range(col):
            dfs(0, c, pacific)
            dfs(row - 1, c, atlantic)
        return list(pacific & atlantic)
                        
            