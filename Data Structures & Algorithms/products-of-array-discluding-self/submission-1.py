class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # change in place - never thought that was an option
        prefix, suffix = [0] * len(nums), [0] * len(nums)
        prefix_val, suffix_val = 1, 1
        for i, num in enumerate(nums):
            prefix[i] = prefix_val
            prefix_val *= num
        for j in range(len(nums))[::-1]:
            suffix[j] = suffix_val
            suffix_val *= nums[j]
        return [u * v for u, v in zip(prefix, suffix)]
        