# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(a, b):
            if not a and b:
                return False
            if a and not b:
                return False
            if not a and not b:
                return True
            if a.val != b.val:
                return False
            left = isSameTree(a.left, b.left)
            right = isSameTree(a.right, b.right)
            return left and right
        def dfs(node1, node2):
            if not node1 or not node2:
                return False
            if isSameTree(node1, node2):
                return True
            left = dfs(node1.left, node2)
            right = dfs(node1.right, node2)
            return left or right
        return dfs(root, subRoot)