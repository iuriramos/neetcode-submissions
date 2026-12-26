# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        depth, level = 0, 1
        queue = deque([(root, level)])
        while queue:
            node, level = queue.popleft()
            depth = max(depth, level)
            for child in (node.left, node.right):
                if child:
                    queue.append((child, level+1))
        return depth

        