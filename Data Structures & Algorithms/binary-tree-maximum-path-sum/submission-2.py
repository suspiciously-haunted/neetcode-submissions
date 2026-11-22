# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        def dfs(node):
            if not node: return 0, float("-inf")
            left_branch, left_max = dfs(node.left)
            right_branch, right_max = dfs(node.right)
            left = max(0, left_branch)
            right = max(0, right_branch)
            branch = node.val + max(left, right)
            best = max(left_max, right_max, node.val + left + right)
            return branch, best
        return dfs(root)[1]