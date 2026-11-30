class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        def backtrack(openN, closeN, curr):
            if len(curr)==n*2:
                res.append(curr)
                return
            if openN<n:
                backtrack(openN+1,closeN,curr+'(')
            if closeN<openN:
                backtrack(openN,closeN+1,curr+')')
        backtrack(0,0,"")
        return res
        
