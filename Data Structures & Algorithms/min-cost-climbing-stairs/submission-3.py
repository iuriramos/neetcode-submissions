class Solution:
    def minCostClimbingStairs(self, stairs: List[int]) -> int:
        n = len(stairs)
        if n < 2:
            return 0
        cost_1, cost_2 = stairs[-1], stairs[-2]
        for i in range(n-2)[::-1]: # n -3, n - 4, ..., 1, 0
            cost_2, cost_1 = (stairs[i] + min(cost_2, cost_1)), cost_2
        return min(cost_2, cost_1)