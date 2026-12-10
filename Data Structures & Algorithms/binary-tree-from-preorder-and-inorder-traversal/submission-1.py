# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # def dfs(pre, ino):
        #     if not pre:
        #         return
        #     for i in range(len(ino)):
        #         if pre[0] == ino[i]:
        #             temp = TreeNode(pre[0])
        #             temp.left = dfs(pre[1:i+1], ino[:i])
        #             temp.right = dfs(pre[i+1:], ino[i+1:])
        #             return temp
        # return dfs(preorder, inorder)
        temp = {val : i for i, val in enumerate(inorder)}
        idx = 0
        def dfs(l, r):
            if l > r:
                return None
            nonlocal idx
            node = TreeNode(preorder[idx])
            idx += 1
            m = temp[node.val]
            node.left = dfs(l , m-1)
            node.right = dfs(m+1, r)
            return node
        return dfs(0, len(inorder)-1)

        