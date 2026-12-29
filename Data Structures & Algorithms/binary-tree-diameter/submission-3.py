# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def longest_path_from(node):
            if node is None:
                return 0
            nonlocal diameter
            longest_left = longest_path_from(node.left) # 0
            longest_right = longest_path_from(node.right) # 0 
            longest, diameter_candidate = 0, 0
            if node.left and node.right:
                diameter_candidate = longest_left + 1 + longest_right + 1
                longest = max(longest_left + 1, longest_right + 1)
            elif node.left:
                diameter_candidate = longest_left + 1 # 1
                longest = longest_left + 1
            elif node.right:
                diameter_candidate = longest_right + 1
                longest = longest_right + 1
            diameter = max(diameter, diameter_candidate)
            return longest
            
        _ = longest_path_from(root) # compute diameter as side effect
        return diameter
        