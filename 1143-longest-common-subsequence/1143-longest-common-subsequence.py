class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        m, n = len(text1), len(text2)

        def f(i, j):
            if i <= 0 or j <= 0:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            if text1[i-1] == text2[j-1]:
                val = 1 + f(i-1, j-1)
            else:
                val = max(f(i-1, j), f(i, j-1))
            memo[(i, j)] = val
            return val
        return f(m, n)