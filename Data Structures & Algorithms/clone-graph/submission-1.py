"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        cloned = {}
        def dfs(node):
            if not node:
                return 
            if node in cloned:
                return cloned[node]
            new_node = Node(node.val)
            cloned[node] = new_node
            for neigh in node.neighbors:
                new_node.neighbors.append(dfs(neigh))
            return new_node
        return dfs(node)











        # if not node:
        #     return
        # visited = set()
        # res = {}
        # def dfs(node):
        #     if not node or node in visited:
        #         return 
        #     visited.add(node)
        #     res[node.val] = [neigh.val for neigh in node.neighbors]
        #     for neigh in node.neighbors:
        #         dfs(neigh)
        # dfs(node)
        # new_nodes = {val: Node(val) for val in res}
        # for val, neigh in res.items():
        #     new_nodes[val].neighbors = [new_nodes[n] for n in neigh] 
        # return new_nodes[node.val]

