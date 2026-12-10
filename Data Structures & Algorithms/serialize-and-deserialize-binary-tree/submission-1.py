# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def dfs(node):
            if not node:
                res.append("#")
                return 
            res.append(str(node.val))
            left = dfs(node.left)
            right = dfs(node.right)
        dfs(root)
        temp = ",".join(res)
        return temp

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        temp = data.split(",")
        i = 0
        def dfs():
            nonlocal i
            val = temp[i]
            i += 1
            if val == "#":
                return 
            else:
                node = TreeNode(int(val))
                node.left = dfs()
            node.right = dfs()
            return node
        return dfs()
