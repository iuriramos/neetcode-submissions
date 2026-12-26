import heapq

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0 # no profit
        max_profit = 0
        lowest_price = prices[0]
        for price in prices:
            if price > lowest_price:
                max_profit = max(max_profit, price-lowest_price)
            lowest_price = min(lowest_price, price)
        return max_profit
        