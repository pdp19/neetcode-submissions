# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            res.append(node.val)
            dfs(node.right)
        dfs(root)
        print(res)
        return res[k-1]
        # count = 0
        # def dfs(node):
        #     if not node:
        #         return
        #     nonlocal count
        #     left = dfs(node.left)
        #     if left is not None:
        #         return left
        #     count += 1
        #     if count == k:
        #         return node.val
        #     return dfs(node.right)
        # return dfs(root)