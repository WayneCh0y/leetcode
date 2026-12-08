class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        stack = []
        m, n = len(grid), len(grid[0])
        for row in range(m):
            for col in range(n):
                if grid[row][col] == 2:
                    stack.append((row, col))
        res = -1
        while stack:
            res += 1
            tmp = stack
            stack = []
            for r, c in tmp:
                for dr, dc in ((-1,0), (1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        stack.append((nr, nc))
                        grid[nr][nc] = 2
        
        for row in range(m):
            for col in range(n):
                if grid[row][col] == 1:
                    return -1
        return max(res, 0)