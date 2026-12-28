class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        test: '', '' → true

        test: 'bb', 'a' → false

        test: 'a', 'a' → true
        '''
        if len(s) != len(t):
            return False
        
        def vocab(word):
            vocabulary = collections.defaultdict(int)
            for ch in word:
                vocabulary[ch] += 1
            return vocabulary

        vocab_s = vocab(s)
        vocab_t = vocab(t)

        return vocab_s == vocab_t