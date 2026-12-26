# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        depth, level = 0, 1
        stack = [(root, level)]
        while stack:
            node, level = stack.pop()
            depth = max(depth, level)
            for child in (node.left, node.right):
                if child:
                    stack.append((child, level+1))
        return depth
        