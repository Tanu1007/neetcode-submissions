class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        curr = []
        res = []
        nums.sort()
        def backtrack(idx):
            if idx==len(nums):
                if curr not in res:
                    res.append(curr[:])
                return
            curr.append(nums[idx])
            backtrack(idx+1)
            curr.pop()
            backtrack(idx+1)
        backtrack(0)
        return res
        