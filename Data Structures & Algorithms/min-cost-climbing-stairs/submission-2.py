class Solution:
    def minCostClimbingStairs(self, stairs: List[int]) -> int:
        n = len(stairs)
        if n < 2:
            return 0
            
        cost = [-1] * len(stairs)
        cost[-1] = stairs[-1]
        cost[-2] = stairs[-2]

        for i in range(n-2)[::-1]: # n -3, n - 4, ..., 1, 0
            cost[i] = stairs[i] + min(cost[i+1], cost[i+2])
        
        return min(cost[0], cost[1])