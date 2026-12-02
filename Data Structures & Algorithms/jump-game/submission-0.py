class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i=0
        farthest = 0
        while i<len(nums):
            if i>farthest:
                return False
            farthest = max(farthest,i+nums[i])
            if farthest>=len(nums)-1:
                return True
            i+=1
        return True
            
            
        