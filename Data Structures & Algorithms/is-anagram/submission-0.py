class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        test: '', '' → true

        test: 'bb', 'a' → false

        test: 'a', 'a' → true
        '''

        vocab_s = collections.Counter(s)
        vocab_t = collections.Counter(t)

        return vocab_s == vocab_t