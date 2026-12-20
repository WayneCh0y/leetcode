class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        n = len(prices)
        discount = [0] * n
        stack = []

        for i, p in enumerate(prices):
            while stack and p <= prices[stack[-1]]:
                idx = stack.pop()
                discount[idx] = p
            stack.append(i)

        res = []
        for i in range(n):
            res.append(prices[i] - discount[i])
        return res