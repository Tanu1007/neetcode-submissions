class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        rows, cols = len(grid), len(grid[0])
        vis = [[False]*cols for _ in range(rows)]
        def dfs(r,c):
            if r<0 or r>=rows or c<0 or c>=cols or vis[r][c] or grid[r][c]==0:
                return 0
            area = 1
            vis[r][c]=True
            for dr,dc in dirs:
                # if not vis[r][c]:
                area += dfs(dr+r,dc+c)
            return area
        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if not vis[r][c] and grid[r][c]==1:
                    area = dfs(r,c)
                    max_area = max(max_area,area)
        return max_area
            
        