class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        longest = [[0] * (n+1) for _ in range(m+1)]
        for i in range(m)[::-1]:     # m-1, m-2, .., 1, 0
            for j in range(n)[::-1]: # n-1, n-2, ..., 1, 0
                if text1[i] == text2[j]:
                    longest[i][j] = 1 + longest[i+1][j+1]
                else:
                    longest[i][j] = max(longest[i+1][j], longest[i][j+1])
        return longest[0][0]

        