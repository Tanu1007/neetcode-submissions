class unionFind:
    def __init__(self,n):
        self.parent = list(range(n))
        self.size = [1]*n
        self.components = n


    def find(self,x):
        if self.parent[x]==x:
            return x
        self.parent[x]=self.find(self.parent[x])
        return self.parent[x]


    def union(self,x,y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x==root_y:
            return
        if self.size[root_x]<self.size[root_y]:
            self.parent[root_x] = root_y
            self.size[root_y]+=self.size[root_x]
        else:
            self.parent[root_y] = root_x
            self.size[root_x]+=self.size[root_y]
        self.components-=1

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = unionFind(n)
        for u,v in edges:
            uf.union(u,v)
        
        return uf.components