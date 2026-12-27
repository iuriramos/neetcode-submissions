import heapq
from collections import defaultdict
# Intent: Exploration
# Approach: Floyd-Warshall algorithm

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, src: int) -> int:
        # pre-processing
        from_to = defaultdict(list)
        for source, target, time in times:
            from_to[source].append((target, time))

        dist = [[float('inf')] * n for _ in range(n)]
        
        for i in range(n):
            dist[i][i] = 0

        for i, adj in from_to.items():
            for j, w in adj:
                dist[i-1][j-1] = w

        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]) 
        
        res = max(dist[src-1])
        return res if res != float('inf') else -1

        
