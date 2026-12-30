class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = list(i for i, num in enumerate(nums) if num == 0)
        if len(zeros) > 1:
            return [0] * len(nums)
        
        product = 1
        for num in nums:
            if num != 0:
                product *= num
        if len(zeros) == 1:
            zero_index = zeros[0]
            return [0] * zero_index + [product] + [0] * (len(nums)-zero_index-1)
        else: # len(zeros) == 0
            return [product//num for num in nums]
