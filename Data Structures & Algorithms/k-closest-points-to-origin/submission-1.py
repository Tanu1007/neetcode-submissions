class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i,point in enumerate(points):
            x,y = point
            dist = abs(x**2+y**2)
            print(dist,i)
            if len(heap)<k:
                heapq.heappush(heap,(-dist,i))
            else:
                if dist<-heap[0][0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap,(-dist,i))
        print(heap)
        res= []
        for _,i in heap:
            res.append(points[i])
        return res

        