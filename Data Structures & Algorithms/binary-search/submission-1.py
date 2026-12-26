class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 0:
            return -1 
        lo, hi = 0, len(nums)
        while lo < hi:
            # mid = (lo+hi)//2
            mid = lo + (hi-lo)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                lo = mid+1
            else: # nums[mid] > target:
                hi = mid
        return -1

    '''
    test 1: '', '1' → -1
    test 2: '1', '1' → 0
        lo, hi = 0, 1
        mid = 0
    test 3: '1, 2, 3', '3' → 2
        lo, hi = 0, 3
        mid = 1

        lo, hi = 2, 3
        mid = 2
    '''