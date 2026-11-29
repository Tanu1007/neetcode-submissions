class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr=[]
        def backtrack(idx):
            if idx==len(nums):
                res.append(curr[:])
                return
            curr.append(nums[idx])    #choose
            backtrack(idx+1)       #explore
            curr.pop()      #undo
            backtrack(idx+1)
            return
        backtrack(0)
        return res
        

        