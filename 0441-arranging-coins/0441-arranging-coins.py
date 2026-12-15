class Solution:
    def arrangeCoins(self, n: int) -> int:
        res = 0
        curr = 1
        while n > 0:
            if curr > n:
                return res
            n -= curr
            res += 1
            curr += 1
        return res