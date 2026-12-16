# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return 0
            l, r = dfs(node.left), dfs(node.right)
            maxVal = max(node.val, l + node.val, r + node.val, l + r + node.val)
            self.res = max(self.res, maxVal)
            return max(node.val, l + node.val, r + node.val)

        self.res = -1000
        dfs(root)
        return self.res