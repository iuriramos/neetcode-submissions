class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0]) if grid else 0

        if m <= 0 or n <= 0:
            return 0

        rottens = []
        for r, row in enumerate(grid):
            for c, status in enumerate(row):
                if status == 2:
                    rottens += [(r, c)]
        
        time = 0
        seen = set(rottens)
        while rottens:
            next_rottens = []
            for (r, c) in rottens:
                for rr, cc in ((r-1, c), (r, c+1), (r+1, c), (r, c-1)):
                    if rr < 0 or rr >= m or cc < 0 or cc >= n:
                        continue
                    if grid[rr][cc] == 1 and (rr, cc) not in seen:
                        seen.add((rr, cc))
                        next_rottens.append((rr, cc))        
            rottens = next_rottens
            if next_rottens:
                time += 1

        for r, row in enumerate(grid):
            for c, status in enumerate(row):
                if status == 1 and (r, c) not in seen:
                    return -1
        else:
            return time
