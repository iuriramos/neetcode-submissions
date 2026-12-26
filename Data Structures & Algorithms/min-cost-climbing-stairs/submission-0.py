from functools import cache

class Solution:
    def minCostClimbingStairs(self, stairs: List[int]) -> int:
        
        @cache
        def cost(i):
            if i >= len(stairs):
                return 0
            return stairs[i] + min(cost(i+1), cost(i+2))
        
        return min(cost(0), cost(1))