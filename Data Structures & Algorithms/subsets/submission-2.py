class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets = []

        def dfs(i, subset):
            if i >= len(nums):
                subsets.append(subset)
                return
            dfs(i+1, subset[:])
            dfs(i+1, subset[:] + [nums[i]])

        dfs(0, subset=[])
        return subsets