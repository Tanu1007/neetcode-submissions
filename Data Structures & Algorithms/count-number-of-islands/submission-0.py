class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        components = 0
        rows = len(grid)
        cols = len(grid[0])
        # visited = [[False]*cols for _ in range(rows)]
        def dfs(r,c):
            if r<0 or r>=rows or c<0 or c>=cols or grid[r][c]=="0":
                return
            grid[r][c]="0"
            for dr,dc in dirs:
                dfs(dr+r,dc+c)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]=="1":
                    dfs(r,c)
                    components+=1
        return components

        