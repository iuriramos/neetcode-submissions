import itertools

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # return [list(itertools.compress(nums, map(int, format(i, 'b')))) for i in range(1 << len(nums))] → IT DOES NOT WORK SO FAR
        n = len(nums)
        return [[nums[j] for j in range(n) if (i & (1 << j))] for i in range(1 << n)]
        