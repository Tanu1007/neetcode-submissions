class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res= []
        curr = []
        def backtrack(idx,target):
            if target == 0:
                res.append(curr[:])
                return 
            if target<0:
                return
            for i in range(idx,len(nums)):
                curr.append(nums[i])
                backtrack(i,target-nums[i])
                curr.pop()
            #backtrack(idx+1)
        backtrack(0,target)
        return res
        
        