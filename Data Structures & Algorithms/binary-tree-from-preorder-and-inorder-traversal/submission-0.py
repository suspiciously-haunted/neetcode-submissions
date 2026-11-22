# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not inorder: return None
        inorder_idx = {}
        for i, node in enumerate(inorder):
            inorder_idx[node] = i
        def dfs(pre, l, r):
            if l>r:
                return None
            node = TreeNode(preorder[pre])
            index = inorder_idx[preorder[pre]]
            leftSize = index - l
            node.left = dfs(pre+1, l, index-1)
            node.right = dfs(pre+leftSize+1, index+1, r)
            return node
        return dfs(0, 0, len(inorder)-1)