# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def both_dfs(node_left, node_right):

            if (not node_left) and (not node_right):
                return True
            if (not node_left) or (not node_right):
                return False
            if node_left.val != node_right.val:
                return False
            return both_dfs(node_left.left, node_right.left) and both_dfs(node_left.right, node_right.right)
        
        return both_dfs(p, q)
