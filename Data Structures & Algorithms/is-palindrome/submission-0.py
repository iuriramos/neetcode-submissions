import string

CHARS = set(string.ascii_lowercase + string.digits)

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        start, end = 0, len(s)-1 # left, right or l, r
        while start < end:
            while start < end and s[start] not in CHARS:
                start += 1
            while start < end and s[end] not in CHARS:
                end -= 1
            if s[start] != s[end]:
                return False
            start, end = start + 1, end - 1
        return True
'''
test 1: '' → True

test 2: ' ' → True

test 3: 'a' → True

test 4: 'aA' → True

test 5: 'a   A  ' → True
'''
        