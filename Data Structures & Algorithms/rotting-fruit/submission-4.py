class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0]) if grid else 0
        if m <= 0 or n <= 0:
            return 0

        rottens = []
        fresh_count = 0
        for r, row in enumerate(grid):
            for c, status in enumerate(row):
                if status == 2:
                    rottens += [(r, c)]
                if status == 1:
                    fresh_count += 1 
        
        time = 0
        while rottens:
            next_rottens = []
            for (r, c) in rottens:
                for rr, cc in ((r-1, c), (r, c+1), (r+1, c), (r, c-1)):
                    if rr < 0 or rr >= m or cc < 0 or cc >= n:
                        continue
                    if grid[rr][cc] == 1:
                        next_rottens.append((rr, cc))        
                        grid[rr][cc] = 2
                        fresh_count -= 1
            rottens = next_rottens
            if next_rottens:
                time += 1
        return time if fresh_count == 0 else -1
