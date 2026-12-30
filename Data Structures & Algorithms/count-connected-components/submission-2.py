class Solution:
    # Intent: Exploration
    # Approach: DFS
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = collections.defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        seen = set()

        def dfs(node):
            if node in seen:
                return False
            seen.add(node)
            for neigh in graph[node]:
                dfs(neigh)
            return True
        
        return sum(1 for node in range(n) if dfs(node))