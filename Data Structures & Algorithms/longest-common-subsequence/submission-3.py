class Solution:

    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        seen = {}

        def search(i, j):
            if i >= len(text1) or j >= len(text2):
                return 0
            if (i, j) in seen:
                return seen[(i, j)]
            if text1[i] == text2[j]:
                matches = 1 + search(i + 1, j + 1)
            else:
                matches = max(search(i+1, j), search(i, j+1))
            seen[(i, j)] = matches
            return matches

        return search(0, 0)

        