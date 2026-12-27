class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumrate(nums):
            complement = target-num
            if complement in seen:
                return [i, seen[complement]]
            seen[num] = i
        return []