class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        memo = {}
        def f(i, j, d):
            if i <= 0 or j <= 0:
                return 0
            if i > m or j > n:
                return 0
            if (i, j, d) in memo:
                return memo[(i, j, d)]
            height = 0
            if grid[i-1][j-1] == 1:
                height = 1 + min(f(i+d, j-1, d), f(i+d, j, d), f(i+d, j+1, d))
            memo[(i, j, d)] = height
            return height
        total = 0
        for i in range(m, 0, -1):
            for j in range(1, n+1):
                total += max(f(i, j, 1) - 1, 0)
        for i in range(1, m+1):
            for j in range(1, n+1):
                total += max(f(i, j, -1) - 1, 0)
        return total