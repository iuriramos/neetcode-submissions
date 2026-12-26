class Solution:

    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        seen = {}

        def search(i, j):
            if i >= len(text1) or j >= len(text2):
                return 0
            if (i, j) in seen:
                return seen[(i, j)]

            matches = 0
            ii, jj = i, j
            while i < len(text1) and j < len(text2) and text1[i] == text2[j]:
                i, j, matches = i + 1, j + 1, matches + 1 
            if matches > 0:
                matches += search(i, j)
            else:
                matches = max(search(i+1, j), search(i, j+1))
            seen[(ii, jj)] = matches
            return matches

        return search(0, 0)

        