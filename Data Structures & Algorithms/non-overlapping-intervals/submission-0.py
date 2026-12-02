class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if len(intervals)<1:
            return 0
        intervals.sort()
        count,n=0,len(intervals)
        last = intervals[0]
        i=1
        while i<n:
            if last[1]>intervals[i][0]:
                count+=1
                last[1] = min(last[1],intervals[i][1])
            else:
                last = intervals[i]
            i+=1
        return count

        
        