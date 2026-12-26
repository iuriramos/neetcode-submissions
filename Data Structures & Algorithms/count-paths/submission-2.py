class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        mem = [0] * (n+1)
        mem[n-1] = 1
        for _ in range(m)[::-1]: # m-1, m-2, ..., 0
            for i in range(n)[::-1]: # n-1, n-2, ..., 0
                mem[i] += mem[i+1]
        return mem[0]
