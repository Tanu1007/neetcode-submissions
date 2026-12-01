"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
# dic org : copy
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        # ans = []
        copy_map = {}
        queue = deque()
        queue.append(node)
        copy_map[node.val] = Node(node.val)
        # root = copy_map[node.val]

        while queue:
            n = queue.popleft()
            cp = copy_map[n.val]
            for i in n.neighbors:
                if i.val not in copy_map:
                    copy_map[i.val]=Node(i.val)
                    queue.append(i)
                cp.neighbors.append(copy_map[i.val])
                
        return copy_map[node.val]
            
        