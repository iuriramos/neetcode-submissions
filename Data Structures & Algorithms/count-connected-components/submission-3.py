class Solution:
    # Intent: Exploration
    # Approach: BFS
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = collections.defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        seen = set()
        count = 0
        for node in range(n):
            if node not in seen:
                queue = collections.deque([node])
                seen.add(node)
                while queue:
                    node = queue.popleft()
                    for neigh in graph[node]:
                        if neigh not in seen:
                            seen.add(neigh)
                            queue.append(neigh)
                count += 1
        return count
