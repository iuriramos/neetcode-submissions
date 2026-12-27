import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # pre-processing
        from_to = defaultdict(list)
        for source, target, time in times:
            from_to[source].append((target, time))

        network_delay = -1
        heap = [(0, k)] # (time taken, node)
        seen = set()
        while heap:
            time_so_far, node = heapq.heappop(heap)
            if node in seen:
                continue
            seen.add(node)
            network_delay = max(network_delay, time_so_far)
            for (next_node, next_time) in from_to[node]:
                next_time_so_far = time_so_far + next_time
                heapq.heappush(heap, (next_time_so_far, next_node))
                
        return network_delay if len(seen) == len(from_to) else -1

        
