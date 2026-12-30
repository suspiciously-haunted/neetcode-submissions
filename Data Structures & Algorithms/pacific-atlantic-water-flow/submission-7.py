class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row, col = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        def dfs(r, c, sea):
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = dr+r, dc+c
                if 0<=nr<row and 0<=nc<col and heights[r][c]<=heights[nr][nc] and (nr, nc) not in sea:
                    sea.add((nr, nc))
                    dfs(nr, nc, sea)
        for r in range(row):
            pacific.add((r, 0))
            atlantic.add((r, col-1))
        for c in range(col):
            pacific.add((0, c))
            atlantic.add((row-1, c))
        for r in range(row):
            dfs(r, 0, pacific)
            dfs(r, col-1, atlantic)
        for c in range(col):
            dfs(0, c, pacific)
            dfs(row-1, c, atlantic)
        return list(pacific & atlantic)