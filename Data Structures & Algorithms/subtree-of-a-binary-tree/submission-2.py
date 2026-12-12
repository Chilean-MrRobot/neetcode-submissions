# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(node):
            def same_dfs(left, right):
                if (left is None) and (right is None):
                    return True
                if (left is None) or (right is None):
                    return False
                if left.val != right.val:
                    return False
                return same_dfs(left.left, right.left) and same_dfs(left.right, right.right)
            if node is None:
                return False
            res = False
            left = dfs(node.left)
            right = dfs(node.right)
            if node.val == subRoot.val:
                res = same_dfs(node, subRoot)
            return res or left or right
        return dfs(root)
