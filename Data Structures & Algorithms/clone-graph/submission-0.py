"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, graph: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        
        seen = {}

        def dfs(node):
            if node.val in seen:
                return seen[node.val]
            cloned_node = Node(node.val)
            seen[node.val] = cloned_node
            for neighbor in node.neighbors:
                cloned_node.neighbors.append(dfs(neighbor))
            return cloned_node

        return dfs(graph)
        