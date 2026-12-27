# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        left, right = 0, 0 

        def diameter(node, pos=0):
            nonlocal left, right
            if node is None:
                return 
            left = min(left, pos)
            right = max(right, pos)
            diameter(node.left, pos-1)
            diameter(node.right, pos+1)

        diameter(root)
        return right-left

        