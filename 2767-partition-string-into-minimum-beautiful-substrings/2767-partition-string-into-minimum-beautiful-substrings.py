class Solution:
    def minimumBeautifulSubstrings(self, s: str) -> int:
        n = len(s)
        powers = {5**k for k in range(7)}
        memo = {}

        def f(i):
            if i > n:
                return 0
            if s[i-1] == '0':
                return float('inf')
            if i in memo:
                return memo[i]
            best = float('inf')
            for j in range(i+1, n+2):
                if int(s[i-1:j-1], 2) in powers:
                    best = min(best, 1 + f(j))
            memo[i] = best
            return best
        
        ans = f(1)
        return -1 if ans == float('inf') else ans
            