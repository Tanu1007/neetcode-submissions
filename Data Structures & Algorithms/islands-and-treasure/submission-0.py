class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows=  len(grid)
        cols = len(grid[0])
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        # ans = [[-2]*cols for _ in range(rows)]
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==0:
                    queue.append((r,c))
        while queue:
            r,c = queue.popleft()
            for dr,dc in dirs:
                nr = dr+r
                nc = dc+c

                if nr>=0 and nr<rows and nc>=0 and nc<cols and grid[nr][nc]==2147483647:
                    grid[nr][nc]=grid[r][c]+1
                    queue.append((nr,nc)) 
        # return grid?