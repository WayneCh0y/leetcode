class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        tislands = 0
        visited = [[False] * n for _ in range(m)]
        valid = [[False] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    tislands += 1
        total = 0
        for row in range(m):
            for col in range(n):
                if visited[row][col]:
                    continue
                visited[row][col] = True
                if grid[row][col] == 0:
                    continue
                stack = [(row, col)]
                size = 0
                flag = False
                while stack:
                    x, y = stack.pop()
                    size += 1
                    if x == 0 or x == m-1 or y == 0 or y == n-1:
                        flag = True
                    for d in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                        dx, dy = x + d[0], y + d[1]
                        if 0 <= dx < m and 0 <= dy < n and grid[dx][dy] == 1:
                            if visited[dx][dy]:
                                continue
                            visited[dx][dy] = True
                            stack.append((dx, dy))
                if flag:
                    total += size
        return tislands - total
