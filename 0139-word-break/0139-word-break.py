class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        memo = {}
        n = len(s)

        def f(i):
            if i > n:
                return True
            if i in memo:
                return memo[i]
            v = False
            for j in range(i, n+1):
                string = s[i-1:j]
                if string in wordDict:
                    v = v or f(j+1)
            memo[i] = v
            return v
        return f(1)