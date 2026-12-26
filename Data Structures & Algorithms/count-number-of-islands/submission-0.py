class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        m = len(grid)
        n = len(grid[0]) if m > 0 else 0

        def dfs(i, j):
            if i < 0 or i >= m:
                return
            if j < 0 or j >= n:
                return
            if grid[i][j] == '0':
                return 
            if (i, j) in seen:
                return
            seen.add((i, j)) # grid[i][j] = '1'
            # dfs(i+1, j), dfs(i, j+1) → should go to all directions
            for ii, jj in ((i+1, j), (i, j+1), (i-1, j), (i, j-1)):
                dfs(ii, jj)

        islands = 0
        for i, row in enumerate(grid):
            for j, num in enumerate(row):
                if  num == '1' and (i, j) not in seen:
                    dfs(i, j)
                    islands += 1
        return islands
        