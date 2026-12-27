import heapq
from collections import defaultdict
# Intent: Exploration
# Approach: DFS, assuming non-cyclic graph
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # pre-processing
        from_to = defaultdict(list)
        for source, target, time in times:
            from_to[source].append((target, time))

        delays = defaultdict(lambda: float('inf'))

        def dfs(node, curr_delay=0):
            if curr_delay >= delays[node]:
                return
            delays[node] = curr_delay
            for next_node, additional_delay in from_to[node]:
                dfs(next_node, curr_delay + additional_delay)

        dfs(k)
        return max(delays.values()) if len(delays) == n else -1

        
