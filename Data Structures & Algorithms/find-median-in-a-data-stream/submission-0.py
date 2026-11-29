class MedianFinder:

    def __init__(self):
        self.first = []   #maxHeap
        self.second = []    #minHeap
        

    def addNum(self, num: int) -> None:
        if not self.first or -self.first[0]>num:
            heapq.heappush(self.first,-num)
        else:
            heapq.heappush(self.second,num)
        if len(self.first)-len(self.second)>1:
            rem = -heapq.heappop(self.first)
            heapq.heappush(self.second,rem)
        elif len(self.second)-len(self.first)>1:
            rem = heapq.heappop(self.second)
            heapq.heappush(self.first,-rem)
        

    def findMedian(self) -> float:
        if len(self.first)==len(self.second):
            return (-self.first[0]+self.second[0])/2
        elif len(self.first)>len(self.second):
            return -self.first[0]
        else:
            return self.second[0]
        
        