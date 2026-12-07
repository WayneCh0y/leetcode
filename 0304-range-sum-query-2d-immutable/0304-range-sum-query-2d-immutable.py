class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        m, n = len(matrix), len(matrix[0])
        prefix = [[0] * (n+1) for _ in range(m+1)]

        for row in range(1, m+1):
            for col in range(1, n+1):
                val = matrix[row-1][col-1]
                prefix[row][col] = val + (prefix[row-1][col] + prefix[row][col-1]) - prefix[row-1][col-1]
        self.A = prefix


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = self.A[row2+1][col2+1]
        a, b = self.A[row1][col2+1], self.A[row2+1][col1]
        overlap = self.A[row1][col1]
        return total - (a+b) + overlap


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)