# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        res = True

        def both_dfs(node_left, node_right):
            nonlocal res
            if (not node_left) or (not node_right):
                if node_left != node_right:
                    return False
                return res
            if node_left.val != node_right.val:
                res = False
                return res
            left = both_dfs(node_left.left, node_right.left)
            right = both_dfs(node_left.right, node_right.right)
            return (res and left and right)
        
        res = both_dfs(p, q)

        return res