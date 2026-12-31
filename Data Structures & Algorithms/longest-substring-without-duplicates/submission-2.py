class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, longest = 0, 0
        seen = set()
        for r, ch in enumerate(s):
            while ch in seen:
                prev_ch = s[l]
                seen.remove(prev_ch)
                l += 1
            seen.add(ch)
            longest = max(longest, r-l+1)
        return longest
        