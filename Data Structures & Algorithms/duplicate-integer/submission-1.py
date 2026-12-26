class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) != len(nums)
        '''
        visited = set()
        for num in nums:
            if num in visited:
                return True
            visited.add(num)
        return False
        '''