class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        perimeter = 0
        dirs = ((-1, 0), (0, -1), (1, 0), (0, 1))
        visited = [[False] * n for _ in range(m)]

        for row in range(m):
            for col in range(n):
                if visited[row][col]:
                    continue
                if grid[row][col] == 0:
                    continue
                visited[row][col] = True
                stack = [(row, col)]
                while stack:
                    x, y = stack.pop()
                    surrounding = 0
                    for d in dirs:
                        dx, dy = x + d[0], y + d[1]
                        if 0 <= dx < m and 0 <= dy < n and grid[dx][dy] == 1:
                            surrounding += 1
                            if not visited[dx][dy]:
                                stack.append((dx, dy))
                                visited[dx][dy] = True
                    perimeter += 4 - surrounding
                break
        return perimeter