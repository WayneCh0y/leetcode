from collections import deque

class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        if k >= m + n - 2:
            return m + n -2
        queue = deque([(0, 0, 0, k)])
        visited = {(0, 0, k)}

        while queue:
            row, col, dist, remaining = queue.popleft()
            if row == m-1 and col == n-1:
                return dist
            for drow, dcol in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                nrow, ncol = drow + row, dcol + col
                if 0 <= nrow < m and 0 <= ncol < n:
                    isObstacle = grid[nrow][ncol]
                    if not isObstacle:
                        if (nrow, ncol, remaining) not in visited:
                            visited.add((nrow, ncol, remaining))
                            queue.append((nrow, ncol, dist + 1, remaining))
                    else:
                        if remaining > 0 and (nrow, ncol, remaining-1) not in visited:
                            visited.add((nrow, ncol, remaining-1))
                            queue.append((nrow, ncol, dist+1, remaining-1))             
        return -1