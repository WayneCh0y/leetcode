class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        memo = {}
        left = [0] * (n+1)
        last = {}
        for i in range(1, n+1):
            c = s[i-1]
            if c in last:
                left[i] = last[c]
                last[c] = i
            else:
                last[c] = i
        
        def f(i):
            if i <= 0:
                return 0
            if i in memo:
                return memo[i]
            val = f(i-1) + (i-left[i]) 
            memo[i] = val
            return val

        res = 0
        for i in range(1, n+1):
            res += f(i)
        return res