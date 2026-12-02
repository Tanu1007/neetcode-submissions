class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left,right = 0,len(matrix[0])-1
        row = -1
        for i in range(len(matrix)):
            if matrix[i][left]==target or matrix[i][right]==target:
                return True
            elif matrix[i][left]<target<matrix[i][right]:
                row = i
                break

        if row==-1:
            return False

        left,right = 0,len(matrix[0])-1
        while left<=right:
            mid = left+(right-left)//2
            if matrix[row][mid]==target:
                return True
            elif matrix[row][mid]>target:
                right=mid-1
            else:
                left = mid+1
        return False


        