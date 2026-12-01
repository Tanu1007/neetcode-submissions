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
        rootx=self.find(x)
        rooty = self.find(y)
        if rootx==rooty:
            return
        if self.size[rootx]<self.size[rooty]:
            self.parent[rootx]=rooty
            self.size[rooty]+=self.size[rootx]
        else:
            self.parent[rooty]=rootx
            self.size[rootx]+=self.size[rooty]
        self.components-=1


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = unionFind(len(edges))
        ans = []
        for u,v in edges:
            if uf.find(u-1)==uf.find(v-1):
                ans = [u,v]
            else:
                uf.union(u-1,v-1)
        return ans

        