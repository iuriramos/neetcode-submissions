class Solution:

    def climbStairs(self, n: int) -> int:
        seen = {-1: 0, 0: 1}

        def climb(k):
            if k in seen:
                return seen[k]
            seen[k] = climb(k-1) + climb(k-2)
            return seen[k]

        return climb(n)