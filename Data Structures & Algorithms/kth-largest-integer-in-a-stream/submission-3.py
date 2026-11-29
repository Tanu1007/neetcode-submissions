class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        for num in nums:
            self.add(num)
        

    def add(self, val: int) -> int:
        # for num in nums:
        if len(self.heap)<self.k:
            heapq.heappush(self.heap,val)
        else:
            if self.heap[0]<val:
                heapq.heappop(self.heap)
                heapq.heappush(self.heap,val)
        # print(self.heap)
        return self.heap[0]
        
