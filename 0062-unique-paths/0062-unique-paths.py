import math
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        total = m + n - 2
        return math.comb(total, m-1)