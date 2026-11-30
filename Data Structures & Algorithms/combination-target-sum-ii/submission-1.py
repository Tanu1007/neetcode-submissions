class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        curr = []
        res = []
        def backtrack(idx,target):
            if target==0:
                if curr not in res:
                    res.append(curr[:])
                return
            if target<0:
                return
            for i in range(idx,len(candidates)):
                if i>idx and candidates[i]==candidates[i-1]:
                    continue
                curr.append(candidates[i])
                backtrack(i+1,target-candidates[i])
                curr.pop()
        backtrack(0,target)
        return res