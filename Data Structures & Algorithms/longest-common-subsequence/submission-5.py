class Solution:
    # Intent: Preferred
    # Approach: dp + space-optimized
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        longest = [0] * (n+1)
        for i in range(m)[::-1]:     # m-1, m-2, .., 1, 0
            prev = 0
            for j in range(n)[::-1]: # n-1, n-2, ..., 1, 0
                curr = longest[j]
                if text1[i] == text2[j]:
                    longest[j] = 1 + prev
                else:
                    longest[j] = max(longest[j], longest[j+1])
                prev = curr
        return longest[0]

        