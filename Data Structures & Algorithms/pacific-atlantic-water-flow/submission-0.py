class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        rows = len(heights)
        cols = len(heights[0])
        vis = []
        res = []
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(r,c,vis):
            if (r,c) in vis:
                return

            vis.add((r,c))
            for dr,dc in dirs:
                nr = dr+r
                nc = dc+c
                if nr>=0 and nr<rows and nc>=0 and nc<cols and heights[nr][nc]>=heights[r][c]:
                    dfs(nr, nc, vis)


        for c in range(cols):
            dfs(0,c,pacific)
        for r in range(rows):
            dfs(r,0,pacific)

        for c in range(cols):
            dfs(rows-1,c,atlantic)
        for r in range(rows):
            dfs(r,cols-1,atlantic)

        for r,c in pacific:
            if (r,c) in atlantic:
                res.append([r,c])

        return res
        