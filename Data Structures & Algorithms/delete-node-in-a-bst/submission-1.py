# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        def dfs(node, parent):
            nonlocal root
            if not node:
                return 
            if key == node.val:
                left = node.left
                right = node.right
                if parent is None:
                    root = left if left else right
                    if left:
                        curr = left
                        while curr.right:
                            curr = curr.right
                        curr.right = right
                elif parent.left is node:
                    parent.left = left if left else right
                    if not left:
                        return
                    curr = left
                    while curr.right:
                        curr = curr.right
                    curr.right = right
                else:
                    parent.right = right if right else left
                    if not right:
                        return
                    curr = right
                    while curr.left:
                        curr = curr.left
                    curr.left = left
                return
            elif key > node.val:
                dfs(node.right, node)
            else:
                dfs(node.left, node)
        dfs(root, None)
        return root