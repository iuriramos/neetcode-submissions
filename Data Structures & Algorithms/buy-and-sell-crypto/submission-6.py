class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        test: [10,1,5,6,7,1]
        '''
        min_so_far, max_so_far = float('inf'), 0
        for price in prices:
            min_so_far = min(min_so_far, price)
            max_so_far = max(max_so_far, price - min_so_far)
        return max_so_far
        