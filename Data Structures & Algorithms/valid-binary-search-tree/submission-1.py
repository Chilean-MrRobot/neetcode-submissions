# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, inf=-1000000001, sup=1000000001):
            if not node:
                return True
            if not (inf < node.val < sup):
                return False
            return dfs(node.left, inf, node.val) and dfs(node.right, node.val, sup)
        return dfs(root)