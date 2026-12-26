from itertools import islice

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        if k < 1:
            raise ValueError('k >= 1')
        self._nums = list(islice(sorted(nums, reverse=True), k))
        self._k = k

    def add(self, val: int) -> int:
        self._add_sort_nums(val)
        return self._nums[-1]

    def _add_sort_nums(self, val): 
        
        def find(lo, hi):
            '''
            3, 3, (*1,) 1, 1; 2

            '''
            while lo < hi:
                mid = (lo+hi)//2
                if self._nums[mid] > val:
                    lo = mid + 1
                else: # self._nums[mid] < val
                    hi = mid
            return lo

        index = find(0, len(self._nums))

        # Grow the list if capacity is available
        if len(self._nums) < self._k:
            self._nums.append(val) # None

        # Discard if outside the top k
        if index == len(self._nums):
            return

        # insert element in the right position
        for i in range(len(self._nums)-1, index, -1): 
            self._nums[i] = self._nums[i-1]
        self._nums[index] = val


        
