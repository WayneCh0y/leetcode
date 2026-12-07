class Solution:
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:
        m, n = len(mat), len(mat[0])
        prefix = [[0] * (n+1) for _ in range(m+1)]
        for row in range(1, m+1):
            for col in range(1, n+1):
                curr = mat[row-1][col-1]
                prev = prefix[row-1][col] + prefix[row][col-1] - prefix[row-1][col-1]
                prefix[row][col] = curr + prev
        answer = [[0] * n for _ in range(m)]
        
        for row in range(m):
            for col in range(n):
                row_top, col_top = max(0, row-k), max(0, col-k)
                row_bot, col_bot = min(m-1, row+k), min(n-1, col+k)
                total = prefix[row_bot + 1][col_bot + 1]
                a, b = prefix[row_top][col_bot + 1], prefix[row_bot + 1][col_top]
                overlap = prefix[row_top][col_top]
                answer[row][col] = total - (a + b) + overlap
        return answer