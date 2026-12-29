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
                for rr, cc in ((r-1, c), (r, c+1), (r+1, c), (r, c-1)):
                    if rr < 0 or rr >= m or cc < 0 or cc >= n:
                        continue
                    if grid[rr][cc] == '1' and (rr, cc) not in seen:
                        seen.add((rr, cc))
                        queue.append((rr, cc))

        islands = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1' and (r, c) not in seen:
                    bfs(r, c)
                    # seen.add((r, c))
                    islands += 1
        return islands