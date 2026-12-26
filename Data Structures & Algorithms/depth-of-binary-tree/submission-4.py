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

        depth = 0
        level = [root]
        while level:
            # level = [child for node in level for child in (node.left, node.right) if child]]
            # depth += 1
            next_level = []
            for node in level:
                for child in (node.left, node.right):
                    if child:
                        next_level.append(child)
            level = next_level
            depth += 1
        return depth
        