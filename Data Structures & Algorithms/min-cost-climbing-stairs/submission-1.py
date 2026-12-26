from functools import cache

class Solution:
    def minCostClimbingStairs(self, stairs: List[int]) -> int:
        mem = {}
        
        def cost(i):
            if i >= len(stairs):
                return 0
            if i in mem:
                return mem[i]
            mem[i] = stairs[i] + min(cost(i+1), cost(i+2))
            return mem[i]
        
        return min(cost(0), cost(1))