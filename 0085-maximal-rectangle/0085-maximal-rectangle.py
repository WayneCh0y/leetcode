class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        left, right = [[-1] * n for _ in range(m)], [[n]*n for _ in range(m)]
        
        for i in range(m):
            stack = []
            for j in range(n):
                while stack and matrix[i][j] == "0":
                    idx = stack.pop()
                    right[i][idx] = j
                if matrix[i][j] == "1":
                    stack.append(j)
        for i in range(m):
            stack = []
            for j in range(n-1, -1, -1):
                while stack and matrix[i][j] == "0":
                    idx = stack.pop()
                    left[i][idx] = j
                if matrix[i][j] == "1":
                    stack.append(j)
        
        res = 0
        for col in range(n):
            height, l, r = 0, -1, n
            for row in range(m):
                if matrix[row][col] == "0":
                    height, l, r = 0, -1, n
                else:
                    height += 1
                    l = max(l, left[row][col])
                    r = min(r, right[row][col])
                    res = max(res, height*(r-l-1))
        return res