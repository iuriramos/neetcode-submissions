class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num1 in enumerate(nums):
            for j, num2 in enumerate(nums):
                if i >= j:
                    continue # NOT break
                if num1 + num2 == target:
                    return [i, j]
        raise ValueError('supposed to find target sum')