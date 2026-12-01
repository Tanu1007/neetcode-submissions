class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i : [] for i in range(numCourses)}
        indegree = [0]*numCourses
        for u,v in prerequisites:
            graph[u].append(v)
            indegree[v]+=1

        queue = deque()
        for node,degree in enumerate(indegree):
            if degree==0:
                    queue.append(node)
        
        top_sort = 0
        while queue:
            node = queue.popleft()
            top_sort+=1
            for n in graph[node]:
                indegree[n]-=1
                if indegree[n]==0:
                    queue.append(n)
            
        if top_sort==numCourses:
            return True
        else:
            return False

        
        