class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        seen = set()
        max_area = float('-inf')
        m, n = len(grid), len(grid[0]) if grid else 0

        def dfs(i, j):
            if i < 0 or i >= m:
                return 0
            if j < 0 or j >= n:
                return 0
            if grid[i][j] == 0:
                return 0
            if (i, j) in seen:
                return 0
            seen.add((i, j))
            area = 1
            for ii, jj in ((i-1, j), (i, j+1), (i+1, j), (i, j-1)):
                area += dfs(ii, jj)
            return area

        for i, row in enumerate(grid):
            for j, val in enumerate(row):
                max_area = max(max_area, dfs(i, j))
                
        return max_area

        