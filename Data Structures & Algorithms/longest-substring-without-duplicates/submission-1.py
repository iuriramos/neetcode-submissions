class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, longest = 0, 0
        index = {}
        for r, ch in enumerate(s):
            if ch in index:
                ll = index[ch]
                l = max(ll+1, l)
            index[ch] = r
            longest = max(longest, r-l+1)
        return longest

        '''
        xyzxyzx
        
        index = (x, 0 → 3)*, (y, 1 → 4), (z, 2), 
        longest = 3
        '''
        