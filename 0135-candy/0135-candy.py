class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        f = [1] * n
        for i in range(n):
            if i == 0:
                continue
            if ratings[i] > ratings[i-1]:
                f[i] = f[i-1] + 1
        g = [1] * n
        for j in range(n-1, -1, -1):
            if j == n-1:
                continue
            if ratings[j] > ratings[j+1]:
                g[j] = g[j+1] + 1
        res = 0
        for k in range(n):
            if k == 0:
                res += g[k]
                continue
            if k == n-1:
                res += f[k]
                continue
            res += max(f[k], g[k])
        return res