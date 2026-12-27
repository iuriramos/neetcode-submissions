class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        lo, hi = 0, 1
        while hi < len(prices):
            if prices[hi] <= prices[lo]:
                lo = hi
            else: #prices[hi] > prices[lo]
                max_profit = max(max_profit, prices[hi]-prices[lo])
            hi += 1
        return max_profit
            