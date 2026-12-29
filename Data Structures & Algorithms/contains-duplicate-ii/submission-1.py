class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Intent: Preferred
        # Approach: space efficient
        visited, count = defaultdict(int), 0
        for i, num in enumerate(nums):
            if num in visited:
                return True
            visited[num] += 1
            if i >= k:
                recycle_num = nums[i-k]
                visited[recycle_num] -= 1
                if visited[recycle_num] == 0:
                    visited.pop(recycle_num)
        return False

        