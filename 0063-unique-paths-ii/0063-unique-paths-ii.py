class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        memo = {}
        def f(i, j):
            if i <= 0 or j <= 0:
                return 0
            if obstacleGrid[i-1][j-1] == 1:
                return 0
            if i == 1 and j == 1:
                return 1
            if (i, j) in memo:
                return memo[(i, j)]
            val = f(i-1, j) + f(i, j-1)
            memo[(i, j)] = val
            return val
        return f(m, n)