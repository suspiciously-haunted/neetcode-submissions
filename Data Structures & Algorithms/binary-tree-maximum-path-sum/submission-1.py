# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        res = float('-inf')
        def branch(node):
            nonlocal res
            if not node: return 0
            left = max(0, branch(node.left))
            right = max(0, branch(node.right))
            res = max(res, node.val + left + right)
            return node.val + max(left, right)
        branch(root)
        return res