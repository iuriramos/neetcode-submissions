class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2:
            raise ValueError('need at least 2 elements in the list')
        nums_indices = sorted(
            (num, i) for i, num in enumerate(nums))
        l, r = 0, len(nums_indices)-1
        while l < r:
            num1, i1 = nums_indices[l] 
            num2, i2 = nums_indices[r]
            total = num1 + num2
            if total == target:
                return list(sorted((i1, i2)))
            elif total < target:
                l += 1
            else: # total > target
                r -= 1
        raise ValueError(f'no two elements summing {target}')
        