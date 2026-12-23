class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        memo = {}
        def f(i, j):
            if (i, j) in memo:
                return memo[(i, j)]
            val = 1
            for d in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                nrow, ncol = i + d[0], j + d[1]
                if 0<=nrow<m and 0<=ncol<n:
                    if matrix[nrow][ncol] < matrix[i][j]:
                        val = max(val, 1+f(nrow, ncol))
            memo[(i, j)] = val
            return val
        res = float('-inf')
        for row in range(m):
            for col in range(n):
                res = max(res, f(row, col))
        return res