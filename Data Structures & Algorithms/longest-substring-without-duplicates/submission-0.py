class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        index = {}
        i, longest = 0, 0
        for j, ch in enumerate(s):
            if ch in index:
                k = index[ch]
                while i <= k: 
                    prev_ch = s[i]
                    del index[prev_ch]
                    i += 1
            # i <= k < j < len(s)
            index[ch] = j
            longest = max(longest, j-i+1)
        return longest

        '''
        xyzxyzx
        
        index = (x, 0 → 3)*, (y, 1 → 4), (z, 2), 
        longest = 3
        '''
        