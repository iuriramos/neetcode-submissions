from functools import cache

class Solution:

    @cache
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        '''
        test 0: '', 'cat' → ''

        test 1: 'cat', 'cat' → 'cat'
            1 + 'at', 'at'
            0 + 'cat', 'at'

        test 2: 'cat', '*c r *a b *t' → 'cat'
            1, 'at, 'rabt' → 3
                max(('t', 'rabt'), ('at', 'abt')) → 2
                    't', 'rabt'
                        max('', 'rabt'), ('t', 'rabt') → 1
                    'at', 'abt'
                        1, 't', 'bt' → 2
                            't', 'bt' → 1

        test 3: '*c *a *t b', '*c r *a b *t' → 'cat'

        test 4: 'a', 'b' → ''

        '''
        if len(text1) == 0 or len(text2) == 0:
            return 0
        
        lcs = self.longestCommonSubsequence
        i = 0
        while i < len(text1) and i < len(text2) and text1[i] == text2[i]:
            i += 1 
        if i > 0:
            return i + lcs(text1[i:], text2[i:])
        else:
            return max(lcs(text1[1:], text2), lcs(text1, text2[1:]))

        