class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # freq_map = {}
        # for task in tasks:
        #     if task not in freq_map:
        #         freq_map[task] = 0
        #     freq_map[task]+=1
        # heap = []
        # for key,value in freq_map.items():
        #     heapq.heappush(heap,-value)
        
        # time=0
        # queue = deque()
        # # print(heap)
        # while heap or queue:
        #     time+=1
        #     if heap:
        #         freq = heapq.heappop(heap)
        #         freq+=1
        #         if freq<0:
        #             queue.append((freq,time+n))

        #     if queue and queue[0][1]==time:
        #         freq, avail = queue.popleft()
        #         heapq.heappush(heap,freq)
        #     # print(queue)
        #     # print(heap)
        # return time
        cycleCounts = [0] * 26
        for task in tasks:
            cycleCounts[ord(task) - ord('A')] += 1

        maxCycles = max(cycleCounts)
        numMax = 0

        for cycle in cycleCounts:
            if cycle == maxCycles:
                numMax += 1


        return max((n+1)*(maxCycles - 1) + numMax, len(tasks))
        