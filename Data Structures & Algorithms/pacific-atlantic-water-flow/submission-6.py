class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row, col = len(heights), len(heights[0])
        def dfs(r, c, sea):
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = dr+r, dc+c
                if 0<=nr<row and 0<=nc<col and (nr, nc) not in sea and heights[nr][nc] >= heights[r][c]:
                    sea.add((nr, nc))
                    dfs(nr, nc, sea)
        pacific = {(r, 0) for r in range(row)}
        pacific |= {(0, c) for c in range(col)}
        atlantic = {(r, col-1) for r in range(row)}
        atlantic |= {(row-1, c) for c in range(col)}
        for r, c in list(pacific):
            dfs(r, c, pacific)
        for r, c in list(atlantic):
            dfs(r, c, atlantic)
        return [list(cell) for cell in pacific & atlantic]