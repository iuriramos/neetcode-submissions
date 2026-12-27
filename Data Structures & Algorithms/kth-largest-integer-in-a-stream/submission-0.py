from collections import deque
from itertools import islice
import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        if k < 1:
            raise ValueError('k >= 1')
        if k > len(nums):
            raise ValueError(f'k={k} should be less or equal to len(nums)={len(nums)}')
        # self.sliding_window = deque(
        #     itertools.islice(sorted(nums, reverse=True), k))
        self.heap = list(islice(sorted(nums, reverse=True), k))
        heapq.heapify(self.heap)


    def add(self, val: int) -> int:
        if val > self.heap[0]:
            heapq.heappush(self.heap, val)
            heapq.heappop(self.heap)
        return self.heap[0]

        
