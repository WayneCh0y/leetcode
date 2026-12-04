class Solution:
    def maxSideLength(self, mat: list[list[int]], threshold: int) -> int:
        m, n = len(mat), len(mat[0])

        pre = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pre[i + 1][j + 1] = (
                    mat[i][j]
                    + pre[i][j + 1]
                    + pre[i + 1][j]
                    - pre[i][j]
                )
        
        def can(mi):
            l, r, t, d = 0, mi-1, 0, mi-1
            while r < n:
                while d < m:
                    total = (pre[d+1][r+1] - pre[t][r+1] - pre[d+1][l] + pre[t][l])
                    if total <= threshold:
                        return True
                    
                    d += 1
                    t += 1
                r += 1
                l += 1
                t, d = 0, mi-1
            return False
        l, r = 1, min(m, n)
        res = 0
        while l <= r:
            mi = (l + r) // 2
            if can(mi):
                res = mi
                l = mi+1
            else:
                r = mi-1
        return res