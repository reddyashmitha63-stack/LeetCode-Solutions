# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxPathSum(self, root):
        path_sum = [float('-inf')]
        def dfs(node):
            if node is None:
                return 0
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))
            path_sum[0] = max(path_sum[0], node.val + left + right)
            return node.val + max(left, right)
        dfs(root)
        return path_sum[0]



        