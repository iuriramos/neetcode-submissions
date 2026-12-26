import heapq

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0 # no profit
        max_profit = 0
        lowest_price = prices[0]
        # heap setup
        heap = []
        heapq.heappush(heap, lowest_price)
        for price in prices:
            lowest_price = heap[0] # peek
            if price > lowest_price:
                max_profit = max(max_profit, price-lowest_price)
            heapq.heappush(heap, price)
        return max_profit
        