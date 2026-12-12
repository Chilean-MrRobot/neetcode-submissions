# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def dfs(node, suma=0):
            if node is None:
                return False
            left = dfs(node.left, suma=suma+node.val)
            right = dfs(node.right, suma=suma+node.val)
            if node.left == node.right == None:
                if suma+node.val == targetSum:
                    return True
            return left or right
        return dfs(root)