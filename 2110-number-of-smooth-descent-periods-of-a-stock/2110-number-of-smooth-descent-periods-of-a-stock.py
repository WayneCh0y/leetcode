class Solution:
    def getDescentPeriods(self, prices: list[int]) -> int:
        n = len(prices)
        f = [1] * n
        total = 1
        for i in range(n):
            if i == 0:
                continue
            if prices[i] + 1 == prices[i-1]:
                f[i] = f[i-1] + 1
            total += f[i]
        return total