class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def gen_subsets(i): 
            if i < len(nums):
                for sub in gen_subsets(i+1):
                    yield sub
                    yield sub + [nums[i]]    
            else:
                yield []    
        return list(gen_subsets(0))