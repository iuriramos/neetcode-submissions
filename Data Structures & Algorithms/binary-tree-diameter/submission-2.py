# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0

        def diameter(node):
            nonlocal max_diameter
            if node is None:
                return 0
            possible_max_diameter, max_node_path = 0, 0 
            max_left_path = diameter(node.left)
            max_right_path = diameter(node.right)
            if node.left:
                possible_max_diameter += (1 + max_left_path)
                max_node_path = max(max_node_path, 1 + max_left_path)
            if node.right:
                possible_max_diameter += (1 + max_right_path)
                max_node_path = max(max_node_path, 1 + max_right_path)
            max_diameter = max(max_diameter, possible_max_diameter)
            return max_node_path

        diameter(root)
        return max_diameter