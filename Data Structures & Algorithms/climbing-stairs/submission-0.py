from functools import cache

class Solution:

    @cache
    def climbStairs(self, n: int) -> int:
        climb = self.climbStairs
        if n < 0:
            return 0
        if n == 0:
            return 1

        return climb(n-1) + climb(n-2)