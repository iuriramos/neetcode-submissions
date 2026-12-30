class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # change in place - never thought that was an option
        res = [0] * len(nums)
        prefix_val, suffix_val = 1, 1
        for i, num in enumerate(nums):
            res[i] = prefix_val
            prefix_val *= num
        for j in range(len(nums))[::-1]:
            res[j] *= suffix_val
            suffix_val *= nums[j]
        return res
        