# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        value = -1
        counter = 0
        def dfs(node):
            nonlocal value
            nonlocal counter
            if not node:
                return
            # optimization 

            dfs(node.left)
            counter += 1
            if counter == k:
                value = node.val
            dfs(node.right)
            
            return

        dfs(root)
        return value
            
        