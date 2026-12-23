class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m, n = len(heights), len(heights[0])
        def can(mi):
            stack = [(0, 0)]
            visited = [[False] * n for _ in range(m)]
            visited[0][0] = True
            while stack:
                x, y = stack.pop()
                if x == m-1 and y == n-1:
                    return True
                for dirs in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                    dx, dy = x + dirs[0], y + dirs[1]
                    if 0 <= dx < m and 0 <= dy < n and not visited[dx][dy]:
                        val = abs(heights[x][y] - heights[dx][dy])
                        if val <= mi:
                            stack.append((dx, dy))
                            visited[dx][dy] = True
            return False
        l, r = 0, 10**6-1
        res = 0
        while l <= r:
            mi = (l+r) // 2
            if can(mi):
                res = mi
                r = mi-1
            else:
                l = mi+1
        return res