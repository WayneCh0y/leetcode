class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        memo = {}
        n = len(prices)
        def f(i, holding):
            if i > n:
                return 0
            if (i, holding) in memo:
                return memo[(i, holding)]
            if holding:
                val = max(prices[i-1] + f(i+2, False), f(i+1, True))
            else:
                val = max(-prices[i-1] + f(i+1, True), f(i+1, False))
            memo[(i, holding)] = val
            return val
        return f(1, False)