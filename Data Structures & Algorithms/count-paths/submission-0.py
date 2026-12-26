class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        seen = {}

        def unique(i, j):
            if (i, j) in seen:
                return seen[(i, j)]
            if i == 1 or j == 1:
                paths = 1
            else:
                paths = unique(i-1, j) + unique(i, j-1)
            seen[(i, j)] = paths
            return paths
        
        return unique(m, n)