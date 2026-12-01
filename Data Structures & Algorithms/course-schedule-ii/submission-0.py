class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i : [] for i in range(numCourses)}
        indegree = [0]*numCourses
        for u,v in prerequisites:
            graph[u].append(v)
            indegree[v]+=1

        queue = deque()
        for node,degree in enumerate(indegree):
            if degree==0:
                    queue.append(node)
        
        top_sort = []
        while queue:
            node = queue.popleft()
            top_sort.append(node)
            for n in graph[node]:
                indegree[n]-=1
                if indegree[n]==0:
                    queue.append(n)
            
        if len(top_sort)==numCourses:
            # print("Hi")
            return top_sort[::-1]
        else:
            return []