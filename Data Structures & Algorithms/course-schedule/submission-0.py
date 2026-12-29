class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        graph = collections.defaultdict(list)

        for a, b in prerequisites:
            graph[b].append(a)
            
        seen = set() 
        visited = set() # detect cycles

        def is_cycle(node):
            seen.add(node)
            visited.add(node)
            for neigh in graph[node]:
                if neigh not in visited:
                    if is_cycle(neigh):
                        return True
                else:
                    return True # cycle
            visited.discard(node)
            return False


        for node in range(n):
            if node not in seen:
                if is_cycle(node):
                    return False
        return True

        