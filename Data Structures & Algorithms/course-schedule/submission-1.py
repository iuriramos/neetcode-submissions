class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        graph = collections.defaultdict(list)

        for a, b in prerequisites:
            graph[b].append(a)
            
        seen = set() 
        visited = set() # detect cycles

        def is_cycle(node):
            if node in visited:
                return True
            visited.add(node)
            if node in seen:
                return False
            seen.add(node)
            for neigh in graph[node]:
                if is_cycle(neigh):
                    return True
            visited.discard(node)
            return False


        for node in range(n):
            if node not in seen and is_cycle(node):
                return False
        return True

        