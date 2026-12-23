class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[False] * n for _ in range(m)]
        max_area = 0

        for row in range(m):
            for col in range(n):
                if visited[row][col]:
                    continue
                visited[row][col] = True
                if grid[row][col] == 0:
                    continue
                stack = [(row, col)]
                res = 1
                while stack:
                    x, y = stack.pop()
                    for dirs in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                        dx, dy = x + dirs[0], y + dirs[1]
                        if 0 <= dx < m and 0 <= dy < n and not visited[dx][dy]:
                            visited[dx][dy] = True
                            if grid[dx][dy] == 1:
                                res += 1
                                stack.append((dx, dy))
                max_area = max(res, max_area)
        return max_area