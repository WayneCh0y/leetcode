class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        memo = {}
        m, n = len(dungeon), len(dungeon[0])

        def f(i, j):
            if i > m or j > n:
                return float("inf")
            if i == m and j == n:
                return max(1, 1 - dungeon[i-1][j-1])
            if (i, j) in memo:
                return memo[(i, j)]
            need = min(f(i+1, j), f(i, j+1))
            memo[(i, j)] = max(1, need - dungeon[i-1][j-1])
            return memo[(i, j)]
        return f(1, 1)            