class Solution:
    def partition(self, s: str) -> List[List[str]]:
        curr= []
        res = []
        def backtrack(idx):
            if idx==len(s):
                res.append(curr[:])
                return
            for i in range(idx,len(s)):
                sub = s[idx:i+1]
                if sub == sub[::-1]:
                    curr.append(sub)
                    backtrack(i+1)
                    curr.pop()
        backtrack(0)
        print(res)
        return res

            