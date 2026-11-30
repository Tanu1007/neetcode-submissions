class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        curr = []
        res = []
        used = [False]*len(nums)
        def backtrack():
            if len(nums) == len(curr):
                res.append(curr[:])
                return
            for i in range(len(nums)):
                if not used[i]:
                    curr.append(nums[i])
                    used[i]=True
                    backtrack()
                    used[i]=False
                    curr.pop()
        backtrack()
        return res
