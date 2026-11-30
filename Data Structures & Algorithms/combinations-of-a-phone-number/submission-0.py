class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        dic = {
            '2':"abc",
            '3':"def",
            '4':"ghi",
            '5':"jkl",
            '6':"mno",
            '7':"pqrs",
            '8':"tuv",
            '9':"wxyz"
        }

        res= []

        def backtrack(idx,curr):
            if idx==len(digits):
                res.append(curr)
                return
            for c in dic[digits[idx]]:
                backtrack(idx+1,curr+c)
                
        backtrack(0,"")
        return res