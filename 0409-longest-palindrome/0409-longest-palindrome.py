class Solution:
    def longestPalindrome(self, s: str) -> int:
        memo = {}
        for c in s:
            if c in memo:
                memo[c] += 1
            else:
                memo[c] = 1
        center = False
        res = 0
        for c in s:
            if memo[c] % 2 == 1 and not center:
                center = True
                res += memo[c]
            elif memo[c] % 2 == 1:
                res += memo[c] - 1
            else:
                res += memo[c]
            memo[c] = 0
        return res