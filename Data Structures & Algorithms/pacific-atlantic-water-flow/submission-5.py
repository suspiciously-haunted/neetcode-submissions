class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row, col = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        def dfs(r,c, sea):
            sea.add((r, c))
            for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                nr, nc = dr+r, dc+c
                if 0<=nr<row and 0<=nc<col and heights[nr][nc]>=heights[r][c] and (nr, nc) not in sea:
                    sea.add((nr, nc))
                    dfs(nr, nc, sea)
        for r in range(row):
            dfs(r, 0, pacific)
            dfs(r, col-1, atlantic)
        for c in range(col):
            dfs(0, c, pacific)
            dfs(row-1, c, atlantic)
        return list(atlantic & pacific)