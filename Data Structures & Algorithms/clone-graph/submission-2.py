"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque

class Solution:
    def cloneGraph(self, graph: Optional['Node']) -> Optional['Node']:
        if graph is None:
            return None
        
        queue = deque([graph])
        cloned_graph = Node(graph.val)
        seen = {graph.val: cloned_graph} # queue pattern!

        while queue:
            node = queue.popleft()
            cloned_node = seen[node.val]
            for neigh in node.neighbors:
                if neigh.val not in seen:
                    cloned_neigh = Node(neigh.val)
                    seen[neigh.val] = cloned_neigh
                    cloned_node.neighbors.append(cloned_neigh)
                    queue.append(neigh)
                else:
                    cloned_node.neighbors.append(seen[neigh.val])

        return seen[graph.val]
        