class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)
        # print(heap)
        while len(heap)>1:
            x = -heapq.heappop(heap)
            y = -heapq.heappop(heap)
            # print (x,y)
            if x<y:
                heapq.heappush(heap,-(y-x))
            else:
                heapq.heappush(heap,-(x-y))
        if heap:
            return -heap[0]
        else:
            return 0
        