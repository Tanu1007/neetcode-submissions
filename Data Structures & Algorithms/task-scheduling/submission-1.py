class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq_map = {}
        for task in tasks:
            if task not in freq_map:
                freq_map[task] = 0
            freq_map[task]+=1
        heap = []
        for key,value in freq_map.items():
            heapq.heappush(heap,-value)
        
        time=0
        # freq_map = sorted(key=lambda x:x[0],reverse=True)
        # while freq_map:
        #     for top in heap:
        #         val,key = top   
        #         if freq_map[key]==0:
        #             del freq_map[key]
                    
        #         else:
        #             freq_map[key]-=1
        #             heapq.heapreplace(heap,val-1)
        #     print(freq_map)

        queue = deque()
        # print(heap)
        while heap or queue:
            time+=1
            if heap:
                freq = heapq.heappop(heap)
                freq+=1
                if freq<0:
                    queue.append((freq,time+n))

            if queue and queue[0][1]==time:
                freq, avail = queue.popleft()
                heapq.heappush(heap,freq)
            # print(queue)
            # print(heap)
        return time
        