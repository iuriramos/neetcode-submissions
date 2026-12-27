class Solution:
    # Intent: Preferred
    # Approach: dp + space-optimized
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1) < len(text2):
            text1, text2 = text2, text1
        m, n = len(text1), len(text2)
        longest = [0] * (n+1)
        for i in range(m)[::-1]:     # m-1, m-2, .., 1, 0
            prev = 0
            for j in range(n)[::-1]: # n-1, n-2, ..., 1, 0
                if text1[i] == text2[j]:
                    longest[j], prev = 1 + prev, longest[j]
                else:
                    longest[j], prev = max(longest[j], longest[j+1]), longest[j]
        return longest[0]

        