class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        memo = {}
        n = len(s)

        def f(i):
            if i > n:
                return 0
            if i in memo:
                return memo[i]
            best = 1 + f(i+1)
            for j in range(i+1, n+2):
                if s[i-1:j-1] in dictionary:
                    best = min(best, f(j))
            memo[i] = best
            return best
        
        return f(1)