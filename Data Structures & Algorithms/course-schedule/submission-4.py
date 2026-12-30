class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        # Intent: Exploration
        # Approach: 3-color DFS
        graph = collections.defaultdict(list)
        for a, b in prerequisites:
            graph[b].append(a)

        colors = [0] * n

        def cycle(node):
            if colors[node] == 1: # visitng
                return True
            if colors[node] == 2: # visited
                return False
            # unvisited node
            colors[node] = 1 # visitng
            for neigh in graph[node]:
                if cycle(neigh):
                    return True
            colors[node] = 2 # visited
            return False

        for node in range(n):
            if cycle(node): 
                return False
        return True
        
        