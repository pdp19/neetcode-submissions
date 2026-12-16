# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        def dfs(node, val):
            nonlocal count
            if not node:
                return 
            if node.val >= val:
                count += 1
            val = max(val, node.val)
            left = dfs(node.left, val)
            right = dfs(node.right, val)
        dfs(root, root.val)
        return count
        