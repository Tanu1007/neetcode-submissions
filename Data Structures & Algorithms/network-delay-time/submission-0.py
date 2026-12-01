class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {i:[] for i in range(1,n+1)}
        for u,v,w in times:
            graph[u].append((v,w))
        dist = [float('inf')]*(n+1)
        dist[k] = 0
        hp = [(0,k)]
        while hp:
            curr,node = heapq.heappop(hp)
            if curr>dist[node]:
                continue
            for nei,w in graph[node]:
                new = curr+w
                if new<dist[nei]:
                    dist[nei]=new
                    heapq.heappush(hp,(new,nei))
        ans = max(dist[1:])
        return ans if ans != float('inf') else -1
     