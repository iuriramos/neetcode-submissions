class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        mem = [[0] * (n+1) for _ in range(m+1)]
        mem[m][n-1] = 1

        for i in range(m)[::-1]: # m-1, m-2, ..., 0
            for j in range(n)[::-1]: # n-1, n-2, ..., 0
                mem[i][j] = mem[i+1][j] + mem[i][j+1]
        
        return mem[0][0]
