from collections import deque
from itertools import islice
import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        if k < 1:
            raise ValueError('k >= 1')
        # self.sliding_window = deque(
        #     itertools.islice(sorted(nums, reverse=True), k))
        self._k = k
        self._heap = list(islice(sorted(nums, reverse=True), k))
        heapq.heapify(self._heap)

    def add(self, val: int) -> int:
        if len(self._heap) < self._k:
            heapq.heappush(self._heap, val) 
        elif len(self._heap) >= self._k and val > self._heap[0]:
            heapq.heappushpop(self._heap, val)
        return self._heap[0]

        
