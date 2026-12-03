class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        memo = {}
        n = len(prices)
        def f(i, holding, k):
            if i > n or k <= 0:
                return 0
            if (i, holding, k) in memo:
                return memo[(i, holding, k)]
            if holding:
                val = max(prices[i-1] + f(i+1, False, k-1), f(i+1, True, k))
            else:
                val = max(-prices[i-1] + f(i+1, True, k), f(i+1, False, k))
            memo[(i, holding, k)] = val
            return val
        return f(1, False, 2)