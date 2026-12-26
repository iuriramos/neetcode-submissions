class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        m, n = min(m, n), max(m, n)
        mem = [0] * (m+1)
        mem[m-1] = 1
        for _ in range(n): # n-1, n-2, ..., 0
            for i in range(m)[::-1]: # m-1, m-2, ..., 0
                mem[i] += mem[i+1]
        return mem[0]
