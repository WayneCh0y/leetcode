class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        # m, n = len(image), len(image[0])
        # starting_color = image[sr][sc]
        # if starting_color == color:
        #     return image

        # stack = [[sr, sc]]
        # while stack:
        #     curr = stack.pop()
        #     row, col = curr[0], curr[1]
        #     if image[row][col] != starting_color:
        #         continue
        #     else:
        #         image[row][col] = color

        #     if row - 1 >= 0:
        #         stack.append([row-1, col])
        #     if col - 1 >= 0:
        #         stack.append([row, col-1])
        #     if row + 1 < m:
        #         stack.append([row+1, col])
        #     if col + 1 < n:
        #         stack.append([row, col+1])
        # return image

        # Claude's solution:
        start = image[sr][sc]
        if start == color:
            return image
        m, n = len(image), len(image[0])
        image[sr][sc] = color
        stack = [(sr, sc)]
        while stack:
            r, c = stack.pop()
            for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and image[nr][nc] == start:
                    image[nr][nc] = color
                    stack.append((nr, nc))
        return image