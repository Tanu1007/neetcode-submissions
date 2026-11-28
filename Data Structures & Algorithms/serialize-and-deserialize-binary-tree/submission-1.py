# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        preorder_traversal  = []
        def preorder(node):
            nonlocal preorder_traversal
            if not node:
                preorder_traversal.append('N')
                # preorder_traversal.append(-1)
                return
            preorder_traversal.append(node.val)
            preorder(node.left)
            preorder(node.right)
            return
        # print(preorder_traversal)
        preorder(root)
        ser=[]
        for num in preorder_traversal:
            ser.append(str(num))
        return ','.join(ser)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data =="":
            return None
        values = data.split(",")
        idx = 0
        def build():
            nonlocal idx
            if values[idx] == 'N':
                idx+=1
                return None
            node = TreeNode(int(values[idx]))
            idx+=1
            node.left = build()
            node.right = build()
            return node
        return build()
