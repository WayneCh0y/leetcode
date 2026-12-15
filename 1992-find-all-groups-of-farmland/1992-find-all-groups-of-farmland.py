class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 0:
                    continue
                stack = [(i, j)]
                land[i][j] = 0
                starting_x, starting_y = i, j
                ending_x, ending_y = i, j
                while stack:
                    x, y = stack.pop()
                    for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        if 0 <= x+dx < m and 0 <= y+dy < n and land[x+dx][y+dy] == 1:
                            stack.append((x+dx, y+dy))
                            land[x+dx][y+dy] = 0
                    ending_x, ending_y = max(x, ending_x), max(y, ending_y)
                res.append([starting_x, starting_y, ending_x, ending_y])
        return res

        # Here is Claude's better answer (49 ms and 33.09 MB):
        # m, n = len(land), len(land[0])
        # res = []
        # for i in range(m):
        #     for j in range(n):
        #         if land[i][j] == 1 and (i == 0 or land[i-1][j] == 0) and (j == 0 or land[i][j-1] == 0):
        #             x, y = i, j
        #             while x+1 < m and land[x+1][j] == 1:
        #                 x += 1
        #             while y+1 < n and land[i][y+1] == 1:
        #                 y += 1
        #             res.append([i, j, x, y])
        # return res