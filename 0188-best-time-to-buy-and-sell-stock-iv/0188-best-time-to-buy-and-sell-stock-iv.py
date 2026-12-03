class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        memo = {}
        n = len(prices)
        def f(i, holding, j):
            if i > n or j <= 0:
                return 0
            if (i, holding, j) in memo:
                return memo[(i, holding, j)]
            if holding:
                val = max(prices[i-1] + f(i+1, False, j-1), f(i+1, True, j))
            else:
                val = max(-prices[i-1] + f(i+1, True, j), f(i+1, False, j))
            memo[(i, holding, j)] = val
            return val
        return f(1, False, k)