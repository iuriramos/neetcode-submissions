class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Intent: Exploratory
        # Approach: BFS
        m = len(grid)
        n = len(grid[0]) if m > 0 else 0
        seen = set()

        def bfs(r, c):
            queue = collections.deque([(r, c)])
            while queue:
                r, c = queue.popleft()
                if (r, c) in seen: 
                    continue
                seen.add((r, c)) # maybe better when queueing
                for rr, cc in ((r-1, c), (r, c+1), (r+1, c), (r, c-1)):
                    if 0 <= rr < m and 0 <= cc < n and grid[r][c] == '1':
                        queue.append((rr, cc))



        islands = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1' and (r, c) not in seen:
                    bfs(r, c)
                    islands += 1
        return islands