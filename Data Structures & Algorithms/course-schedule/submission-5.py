class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * n
        
        graph = collections.defaultdict(list)
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1

        queue = collections.deque(i for i, d in enumerate(indegree) if d == 0)
        while queue:
            node = queue.popleft()
            for neigh in graph[node]:
                indegree[neigh] -= 1
                if indegree[neigh] == 0:
                    queue.append(neigh)
        return not any(indegree)
        

        