class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Intent: Exploratory
        # Approach: sort

        if len(s) != len(t):
            return False
        return list(sorted(s)) == list(sorted(t))
        