class Solution:
    def climbStairs(self, n: int) -> int:
        # Basically fib(n)
        if n == 0 or n == 1:
            return n
        a, b = 1, 1
        for i in range(1, n+1):
            a, b = b, a+b
        return a