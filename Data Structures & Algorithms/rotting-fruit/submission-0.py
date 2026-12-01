class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        time=0
        queue=deque()
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        max_time = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==2:
                    queue.append((r,c,0))
        while queue:
            r,c,time = queue.popleft()
            max_time = max(max_time,time)
            for dr,dc in dirs:
                nr = dr+r
                nc = dc+c
                if nr>=0 and nr<rows and nc>=0 and nc<cols and grid[nr][nc]==1:
                    grid[nr][nc]=2
                    queue.append((nr,nc,time+1))
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1
        return max_time

        