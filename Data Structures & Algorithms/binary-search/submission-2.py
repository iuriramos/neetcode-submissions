class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def seek(lo, hi):
            if lo >= hi:
                return -1
            mid = (lo+hi)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return seek(mid+1, hi)
            else:
                return seek(lo, mid)
        return seek(0, len(nums))