class Solution:
    def solve(self, board: List[List[str]]) -> None:
        edge = set()
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        rows,cols = len(board),len(board[0])
        def dfs(r,c,edge):
            if (r,c) in edge:
                return
            edge.add((r,c))
            for dr,dc in dirs:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] == "O":
                        dfs(nr, nc, edge)       
        for r in range(rows):
            if board[r][0] == "O":
                dfs(r,0,edge)
        for c in range(cols):
            if board[0][c] == "O":
                dfs(0,c,edge)
        for r in range(rows):
            if board[r][cols-1] == "O":
                dfs(r,cols-1,edge)
        for c in range(cols):
            if board[rows-1][c] == "O":
                dfs(rows-1,c,edge)

        for r in range(rows):
            for c in range(cols):
                if (r,c) not in edge and board[r][c]=="O":
                    board[r][c]="X"
        
        