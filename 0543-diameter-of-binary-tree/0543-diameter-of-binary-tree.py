# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def diameterOfBinaryTree(self, root):
        max_diameter=[0]
        def height(root):
            if root is None:
                return 0
            left_height=height(root.left)
            right_height=height(root.right)
            result=left_height+right_height
            max_diameter[0]=max(max_diameter[0],result)
            return max(left_height,right_height)+1
        height(root)
        return max_diameter[0]
        