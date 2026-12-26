class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        nums = list(sorted(nums))
        
        def search(i, target, combination):
            if target == 0:
                yield combination
                return
            if i >= len(nums) or target < 0:
                return 
            if nums[i] > target:
                return
            yield from search(i, target-nums[i], combination + [nums[i]])
            yield from search(i+1, target, combination)

        return [combination for combination in search(0, target, combination=[])]