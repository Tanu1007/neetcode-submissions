class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = [[False]*cols for _ in range(rows)]
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        def backtrack(row,col,idx):
            if idx==len(word):
                return True
            if row<0 or row>=rows or col<0 or col>=cols or visited[row][col] or board[row][col]!=word[idx]:
                return False
            visited[row][col]=True
            for dr,dc in directions:
                nr = row+dr
                nc = col+dc
                res = backtrack(nr,nc,idx+1)
                if res:
                    return True
            visited[row][col]=False
            return False

        for r in range(0,rows):
            for c in range(0,cols):
                if word[0]==board[r][c]:
                    if backtrack(r,c,0):
                        return True
        return False
                
        