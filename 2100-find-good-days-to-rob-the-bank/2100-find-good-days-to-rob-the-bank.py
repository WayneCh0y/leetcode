class Solution:
    def goodDaysToRobBank(self, security: list[int], time: int) -> list[int]:
        n = len(security)
        f = [1] * n
        for i in range(n):
            if i == 0:
                continue
            if security[i] <= security[i-1]:
                f[i] = f[i-1] + 1
        g = [1] * n
        for j in range(n-1, -1, -1):
            if j == n-1:
                continue
            if security[j] <= security[j+1]:
                g[j] = g[j+1] + 1
        start, end = time, n-time
        res = []
        for k in range(start, end):
            if f[k] >= time + 1 and g[k] >= time + 1:
                res.append(k)
        return res