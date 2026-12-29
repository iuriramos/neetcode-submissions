class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = list(nums) 
        heapq.heapify(self.heap)
        self.k = k
        while self.k < len(self.heap):
            heapq.heappop(self.heap)
        # invariant k >= len(heap)

    def add(self, val: int) -> int:
        # invariant k >= len(heap)
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        else:
            heapq.heappushpop(self.heap, val)
        return self.heap[0]
