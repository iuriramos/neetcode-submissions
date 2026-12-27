class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Intent: Exploratory
        # Approach: Shortest Path Faster Algorithm (SPFA)
        from_to = collections.defaultdict(list)
        for source, target, time in times:
            from_to[source].append((target, time))

        dist = [float('inf')] * n
        queue = collections.deque([(k, 0)])
        while queue:
            node, curr_delay = queue.popleft()
            if dist[node-1] <= curr_delay:
                continue
            dist[node-1] = curr_delay
            for neigh, additional_delay in from_to[node]:
                if dist[neigh-1] > curr_delay + additional_delay:
                    queue.append((neigh, curr_delay + additional_delay))
        res = max(dist)
        return res if res != float('inf') else -1

