class Solution:
    def networkDelayTime(self, delays: List[List[int]], n: int, k: int) -> int:
        # Intent: Exploration
        # Approach: Bellman-Ford Algorithm + prunning
        dist = [float('inf')] * n
        dist[k-1] = 0

        for _ in range(n-1):
            updated = False
            for i, j, delay in delays:
                if dist[i-1] + delay < dist[j-1]:
                    dist[j-1] = dist[i-1] + delay
                    updated = True
            if not updated:
                break

        res = max(dist)
        return res if res != float('inf') else -1 
