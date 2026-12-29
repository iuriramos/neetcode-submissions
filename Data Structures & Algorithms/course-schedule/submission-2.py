class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        graph = collections.defaultdict(list)
        for a, b in prerequisites:
            graph[b].append(a)
        
        visited = set()
        visiting = set()

        def dfs(node):
            if node in visiting:
                return False
            if node in visited:
                return True
            visited.add(node)
            visiting.add(node)
            for neigh in graph[node]:
                if not dfs(neigh):
                    return False
            visiting.discard(node)
            return True
        
        for node in range(n):
            if not dfs(node):
                return False
        return True